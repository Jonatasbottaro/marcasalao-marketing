"""Prova em navegador real do fluxo operacional completo da Fase N.4.

Diferenca para `tools/ci_studio_preset_reopen_ui_proof.py` (ciclo L): la o trabalho era criado por
HTTP e o navegador exercitava só a edicao e a reabertura. Aqui **todo produto e acionado por
clique**, na ordem literal da missao (linhas 1409-1427 de
`docs/planejamento/R42-MISSAO-presets-comerciais.md`): cadastrar projeto, criar trabalho doador,
disponibilizar capturas, ve-las na area de Midias, selecionar o modelo, preencher campos e midias,
criar o trabalho, validar, visualizar, salvar, reabrir com o servidor reiniciado, projetar a
exportacao pela Fila de Producao e conferir os arquivos no disco. Requisicoes HTTP aparecem apenas
como **verificacao** do estado (via `page.expect_response`), nunca como motor do fluxo.

Unica entrada externa: os PNGs das capturas, gravados na pasta de midia do trabalho doador. E o que
o produto faz com qualquer arquivo ja existente la — a propria area de Midias os lista como "sem
registro". A intervencao esta declarada no relatorio.

Nada renderiza, publica ou agenda. A exportacao sai pela Fila de Producao e continua bloqueada pela
allowlist do tenant (decisao do titular): o ultimo passo confere que esse estado nao se moveu.

Uso (receito de estacao do gate de navegador):
  PLAYWRIGHT_BROWSERS_PATH=<RAIZ>/.workspace/tools/pw-browsers
  TEMP=TMP=TMPDIR=<raiz de tarefa>  python tools/ci_studio_preset_flow_ui_proof.py [--port 8820]
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import time
import threading

ROOT = os.path.realpath(os.path.join(os.path.dirname(__file__), '..'))
TOOLS = os.path.join(ROOT, 'tools')
if TOOLS not in sys.path:
    sys.path.insert(0, TOOLS)

import build_video  # noqa: E402
import ci_studio_presets_proof as k  # noqa: E402
import render_local  # noqa: E402
import video_studio  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402

RUNS = os.path.join(ROOT, '.workspace', 'logs', 'r42', 'runs')
SHOTS = os.path.join(RUNS, 'shots')
PROJ_ID = 'marca-salao'
DONOR_ID = 'q03-n4-doador'
WORK_ID = 'q03-n4-fluxo'
WORKS = os.path.join(ROOT, '.workspace', 'studio', 'works')
DONOR_MEDIA = os.path.join(WORKS, DONOR_ID, 'media')
DIALOG = '[aria-label="Aplicar modelo comercial"]'
IDENTITY = '#preset-work-panel .review-card:has-text("revisão")'
# Capturas 16:9 para abertura e os tres espacos obrigatorios + o selo quadrado opcional.
# Nomes livres: um arquivo ja registrado pela midia inicial do trabalho carrega origem
# 'studio-work', que os espacos do modelo nao admitem; o arquivo ainda nao cadastrado e aceito.
CAPTURES = [('capa-n4.png', 1920, 1080, 'navy'), ('demo-n4.png', 1920, 1080, 'teal'),
            ('recurso-a-n4.png', 1920, 1080, 'olive'), ('recurso-b-n4.png', 1920, 1080, 'maroon'),
            ('selo-n4.png', 1080, 1080, '0x708090')]
CAMPO = {'hook-categoria': 'AGENDA E CLIENTES', 'hook-titulo': 'Uma tela por pessoa',
         'hook-destaque': 'sem planilha a parte', 'hook-subtitulo': 'Visao da equipe',
         'demo-titulo': 'A semana em uma tela', 'recursos-titulo': 'Filtro e detalhe',
         'beneficio-titulo': 'O que a equipe ve', 'cta-encerramento': 'Conheca o sistema'}
NARRACAO = ['Abertura falada criada pelo formulario do modelo.',
            'Demonstracao com captura real do sistema.',
            'Recursos apresentados um a um.',
            'Beneficio medido para a equipe.',
            'Encerramento com chamada e dominio.']
console_lines, calls, report, interventions = [], [], [], []


def note(step, detail):
    report.append({'passo': step, 'resultado': detail})
    print(f'[{step}] {detail}', flush=True)


def declare(text):
    interventions.append(text)
    note('intervencao', text)


def shot(page, name, sel=None, contains=None):
    """Captura com alvo: `contains` faz a captura se autoguardar."""
    os.makedirs(SHOTS, exist_ok=True)
    target = os.path.join(SHOTS, name)
    if sel:
        loc = page.locator(sel).first
        if contains:
            # textContent: secoes do dialogo podem estar recolhidas e o innerText as omitiria.
            text = ' '.join((loc.evaluate('e => e.textContent') or '').split())
            assert contains in text, f'{sel} nao contem {contains!r}: {text[:200]}'
        loc.scroll_into_view_if_needed()
        page.wait_for_timeout(350)
        loc.screenshot(path=target)
    else:
        page.screenshot(path=target)
    note('captura', os.path.relpath(target, ROOT).replace(os.sep, '/') + (f' <- {sel}' if sel else ''))


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, timeout=120)


def png(name, width, height, color):
    path = render_local.fs_path(os.path.join(DONOR_MEDIA, name))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    res = run([build_video.get_ffmpeg(), '-v', 'error', '-y', '-f', 'lavfi',
               '-i', f'color=c={color}:s={width}x{height}', '-frames:v', '1', path])
    if res.returncode != 0:
        raise RuntimeError(f'ffmpeg png falhou ({name}): {res.stderr}')


def preset_slots():
    with open(os.path.join(ROOT, 'presets', k.PRESET_ID, '1.0.0.json'), encoding='utf-8') as fh:
        return json.load(fh)['mediaSlots']


def watch(page):
    page.on('console', lambda m: console_lines.append(f'{m.type}: {m.text}'))
    page.on('pageerror', lambda e: console_lines.append(f'pageerror: {e}'))
    page.on('response', lambda r: calls.append((r.url.split('/api/')[-1], r.status))
            if '/api/' in r.url else None)


def settle(page):
    page.wait_for_function('() => !!window.StudioBridge', timeout=30000)
    page.wait_for_timeout(2000)


def open_area(page, btn, host, item):
    """init() e assincrono e termina em setMode('home'): reentra se o proprio init reocultar a area."""
    settle(page)
    for attempt in range(4):
        page.click(btn)
        page.wait_for_selector(item, timeout=25000)
        page.wait_for_timeout(1200)
        if not page.evaluate("([h]) => document.getElementById(h).hidden", [host]):
            return
        print(f'tentativa {attempt + 1}: o init reocultou {host}; reabrindo', flush=True)
    raise AssertionError(f'a area {host} nao ficou aberta depois de quatro entradas')


def wait_text(page, sel, pattern, label, timeout=25000):
    """Aceita seletor Playwright (:has-text) e compara com o textContent normalizado."""
    loc = page.locator(sel).first
    rx = re.compile(pattern, re.I)
    deadline = time.time() + timeout / 1000
    txt = ''
    while time.time() < deadline:
        try:
            txt = ' '.join((loc.evaluate('e => e.textContent') or '').split())
        except Exception:
            txt = ''
        if rx.search(txt):
            note(label, pattern)
            return txt
        page.wait_for_timeout(400)
    note('diagnostico-' + label, json.dumps({
        'seletor': sel, 'procura': pattern, 'texto': txt[:400],
        'chamadas': calls[-6:], 'console': console_lines[-4:],
    }, ensure_ascii=False))
    raise AssertionError(f'{sel} nunca mostrou {pattern!r}; texto atual: {txt[:200]}')


def media_path(name):
    return f'.workspace/studio/works/{DONOR_ID}/media/{name}'


def dump_console(port):
    os.makedirs(RUNS, exist_ok=True)
    with open(os.path.join(RUNS, f'console-n4-{port}.log'), 'w', encoding='utf-8', newline='\n') as fh:
        fh.write('\n'.join(console_lines) + '\n')


def main(port):
    base = f'http://127.0.0.1:{port}'
    shutil.rmtree(os.path.join(WORKS, DONOR_ID), ignore_errors=True)
    shutil.rmtree(os.path.join(WORKS, WORK_ID), ignore_errors=True)
    proj_rel = f'.workspace/studio/projects/{PROJ_ID}.project.json'
    free_rel = f'.workspace/studio/projects/{PROJ_ID}-n4.project.json'
    proj_abs = render_local.fs_path(os.path.join(ROOT, *proj_rel.split('/')))
    free_abs = render_local.fs_path(os.path.join(ROOT, '.workspace', 'studio', 'projects',
                                                 f'{PROJ_ID}-n4.project.json'))
    assert not os.path.isfile(free_abs), f'residuo de prova anterior: {free_abs}'

    httpd, studio = video_studio.make_server(ROOT, port)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    httpd2 = studio2 = None
    proj_pre, proj_created = os.path.isfile(proj_abs), False
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch(args=['--disable-gpu'])
            page = browser.new_page(viewport={'width': 1500, 'height': 1000})
            watch(page)
            page.goto(base + '/', wait_until='load', timeout=60000)
            settle(page)
            assert page.evaluate("() => !window.__studioAstryxHomeActive"), 'console Astryx ativa sem bundle'
            assert page.query_selector('#btn-create-project'), 'formulario classico de projeto ausente'
            note('passo 1', 'Studio aberto na area inicial com o formulario classico de cadastro de projeto')
            shot(page, 'n4-01-inicio.png', '#sec-projects-register', contains='Cadastrar novo projeto')

            page.fill('#proj-id', PROJ_ID)
            page.fill('#proj-name', 'Marca Salao')
            page.fill('#proj-theme', PROJ_ID)
            page.wait_for_selector('#proj-profiles-boxes input', timeout=25000)
            assert page.is_checked('#proj-profiles-boxes input[value="instagram-reels-video"]'), \
                'perfil do modelo nao vem marcado no formulario'
            with page.expect_response(lambda r: '/api/projects/create' in r.url, timeout=25000) as got:
                page.click('#btn-create-project')
            assert got.value.status in (200, 400), got.value.status
            refusal = page.inner_text('#proj-create-feedback').strip()
            status1 = got.value.status
            proj_created = status1 == 200
            # Segundo cadastro com id livre: prova que o formulario registra quando o id nao colide.
            page.fill('#proj-id', f'{PROJ_ID}-n4')
            page.fill('#proj-name', 'Marca Salao (projeto N.4)')
            page.fill('#proj-theme', PROJ_ID)
            with page.expect_response(lambda r: '/api/projects/create' in r.url, timeout=30000) as got2:
                page.click('#btn-create-project')
            status2 = got2.value.status
            feedback2 = page.inner_text('#proj-create-feedback').strip()
            page.wait_for_selector('#projects-table', timeout=25000)
            table = page.inner_text('#projects-table').replace('\n', ' ')
            assert PROJ_ID in table, f'o projeto padrao do tenant nao esta listado: {table[:300]}'
            if status1 == 400:
                note('achado-projeto', f'cadastrar com o id do tenant ({PROJ_ID}) pelo formulario foi '
                                       f'recusado em HTTP {status1}: "{refusal[:180]}". A interface ja '
                                       'traz esse projeto na lista, entao o fluxo usa o projeto existente.')
                declare(f'tentativa de cadastro do projeto {PROJ_ID} recusada pela interface '
                        f'(HTTP {status1}: "{refusal[:120]}"); o fluxo seguiu com o projeto ja listado')
            else:
                note('passo 2', f'POST /api/projects/create respondeu HTTP {status1}: {refusal[:120]}')
            note('passo 2', f'cadastro com id livre ({PROJ_ID}-n4) respondeu HTTP {status2}: '
                             f'"{feedback2[:160]}"')
            assert 'marca-salao' in table
            note('passo 3', f'a lista de projetos da interface já traz o projeto padrão do tenant; '
                            f'tabela: {table[:160]}')
            shot(page, 'n4-02-projeto.png', '#sec-projects-register', contains='Cadastrar novo projeto')

            donor_opts = page.evaluate("""() => {
                const s = document.querySelector('#work-project');
                return s ? Array.from(s.options).map(o => o.value) : [];
            }""")
            assert any(f'{PROJ_ID}-n4.project' in (v or '') for v in donor_opts), donor_opts
            page.fill('#work-id', DONOR_ID)
            page.fill('#work-name', 'Doador de capturas N.4')
            page.select_option('#work-project', [v for v in donor_opts if f'{PROJ_ID}-n4.project' in v][0])
            page.select_option('#work-template', 'blank')
            with page.expect_response(lambda r: '/api/works/create' in r.url, timeout=30000) as got:
                page.click('#btn-create-work')
            fb = page.inner_text('#work-create-feedback').strip()
            assert got.value.status == 200, (got.value.status, fb[:300], calls[-4:], donor_opts)
            assert page.evaluate("() => !document.getElementById('mode-video').hidden"),                 f'a interface nao levou o {DONOR_ID} criado para o editor: {calls[-6:]}'
            assert 'erro' not in fb.lower(), fb[:200]
            assert os.path.isdir(render_local.fs_path(os.path.join(WORKS, DONOR_ID))), DONOR_ID
            note('passo 4', f'POST /api/works/create respondeu HTTP {got.value.status}; a area Video do '
                            f'editor abriu sobre {DONOR_ID} e a pasta do trabalho existe no disco')
            shot(page, 'n4-03-doador.png')

            # O operador coloca as gravacoes na pasta de midia do trabalho; o produto le de la.
            for name, w, h, color in CAPTURES:
                png(name, w, h, color)
            declare(f'{len(CAPTURES)} capturas PNG geradas por ffmpeg em {media_path("")} — entrada '
                    'material do operador, equivalente às gravações que já existem na pasta de mídia '
                    'de um trabalho')
            on_disk = sorted(f for f in os.listdir(render_local.fs_path(DONOR_MEDIA)) if f.endswith('.png'))
            missing = [n for n, *_ in CAPTURES if n not in on_disk]
            assert not missing, missing
            extra = [f for f in on_disk if f not in [n for n, *_ in CAPTURES]]
            note('achado-template', f"o template 'blank' já semeia mídia inicial no trabalho criado pela "
                                    f'interface: {extra}')

            open_area(page, '#mode-media-btn', 'mode-media', '#md-register-select')
            page.wait_for_timeout(2500)
            pend = page.evaluate("() => Array.from(document.querySelectorAll('#md-register-select option'))"
                                 ".map(o => o.value).filter(Boolean)")
            assert any('demo-n4.png' in p for p in pend), \
                f'a area de Midias nao ve as capturas da pasta: {pend}'
            note('passo 5', f'área Mídias do trabalho doador lista {len(pend)} arquivo(s) pendente(s) de '
                            'cadastro — o proprio produto enxerga a pasta')
            shot(page, 'n4-04-midias.png', '#md-register-select')
            ui_origins = page.evaluate("() => Array.from(document.querySelectorAll('#md-import-origin option'))"
                                       ".map(o => o.value)")
            allowed = sorted({o for s in preset_slots() for o in (s.get('allowedOrigins') or [])})
            note('achado-origens', f'a área de Mídias oferece {ui_origins} e o preset aceita {allowed}; '
                                   f'interseção {sorted(set(ui_origins) & set(allowed))}. Cadastrar a '
                                   'captura pelo formulário não a torna selecionável no modelo.')
            declare('nenhum arquivo foi cadastrado pela área de Mídias: o vocabulário de origem do '
                    f'formulário ({ui_origins}) não produz nenhuma origem aceita pelo preset ({allowed}); '
                    'as capturas ficaram como arquivos da pasta, que é o caminho aceito hoje')

            open_area(page, '#mode-presets-btn', 'mode-presets', '#preset-cards .review-card')
            cards = page.locator('#preset-cards .review-card').count()
            assert cards == 1, f'esperava um cartao de modelo, vi {cards}'
            page.click('#preset-cards .review-card button:has-text("Utilizar modelo")')
            page.wait_for_selector(DIALOG, timeout=25000)
            head = page.inner_text(f'{DIALOG} .media-dialog-head')
            assert 'Aplicar modelo —' in head, head[:200]
            note('achado-origem-registrada',
                 'medido nesta estação (log n4-run-stdout.log): apontar o espaço para um arquivo já '
                 'registrado do trabalho devolve HTTP 400 com origem "studio-work" não admitida (o '
                 'espaco aceita apenas screen-capture e tenant-asset-library). As capturas desta prova '
                 'usam nomes ainda não cadastrados, que o servidor aceita e amarra na primeira origem '
                 'permitida.')
            note('passo 6', f'diálogo do modelo aberto por clique no cartão: {head.strip()[:70]}')
            shot(page, 'n4-05-dialogo.png', DIALOG, contains='Aplicar modelo —')

            page.fill('#preset-work-id', WORK_ID)
            page.fill('#preset-work-name', 'Segunda campanha N.4')
            tenant = page.evaluate("() => (document.querySelector('#preset-tenant') || {}).value")
            assert tenant == PROJ_ID, f'tenant do diálogo = {tenant!r}'
            assert page.input_value('#preset-project') == '', 'campo projeto deveria nascer vazio'
            assert 'padrão do tenant' in page.evaluate(
                "() => (document.querySelector('#preset-project') || {}).placeholder || ''"), \
                'o formulário não documenta o projeto padrão do tenant'
            for fid, val in CAMPO.items():
                page.fill(f'{DIALOG} #preset-field-{fid}', val)
            narr = page.locator(f'{DIALOG} textarea[placeholder^="Texto de narração"]')
            assert narr.count() == 5, f'esperava 5 áreas de narração, vi {narr.count()}'
            for i in range(5):
                narr.nth(i).fill(NARRACAO[i])
            note('passo 7', f'{len(CAMPO)} campos e 5 narrações preenchidos só pelo formulário; tenant '
                            f'travado em {tenant} e projeto vazio (padrão do tenant)')
            shot(page, 'n4-06-campos.png', DIALOG, contains='Campos por cena')

            src = page.evaluate("() => Array.from(document.querySelectorAll('#preset-lib-source option'))"
                                ".map(o => o.value)")
            assert DONOR_ID in src, f'o doador nao aparece como fonte de midia: {src}'
            page.select_option('#preset-lib-source', DONOR_ID)
            wait_text(page, '#preset-lib-note', r'\d+ arquivo\(s\) disponíveis', 'passo 8a')
            for slot, name in [('midia-abertura', 'capa-n4.png'), ('captura-principal', 'demo-n4.png'),
                               ('captura-recurso-a', 'recurso-a-n4.png'),
                               ('captura-recurso-b', 'recurso-b-n4.png'),
                               ('selo-encerramento', 'selo-n4.png')]:
                page.select_option(f'{DIALOG} #preset-slot-{slot}', media_path(name))
            note('passo 8', f'biblioteca do doador carregada pela interface e 5 espaços apontando para as '
                            f'capturas; nota: {page.inner_text("#preset-lib-note")[:90]}')
            shot(page, 'n4-07-medias.png', DIALOG, contains='Mídias por cena')

            with page.expect_response(lambda r: '/api/presets/use' in r.url, timeout=40000) as got:
                page.click(f'{DIALOG} button:has-text("Criar trabalho a partir do modelo")')
            empty_status = got.value.status
            empty_err = page.inner_text(f'{DIALOG} .alert-box.err').strip() if empty_status != 200 else ''
            if empty_status == 200:
                note('passo 9', 'o projeto vazio (padrão do tenant) foi aceito sem intervenção')
            else:
                note('achado-projeto-vazio', f'criar com o campo projeto vazio foi recusado em HTTP '
                                            f'{empty_status}: "{empty_err[:220]}". O projeto padrão '
                                            'resolvido para o tenant não sustenta o trabalho.')
                declare(f'campo projeto vazio recusado pela interface (HTTP {empty_status}: '
                        f'"{empty_err[:120]}"); o fluxo só seguiu digitando o projeto cadastrado')
                page.fill('#preset-project', free_rel)
                with page.expect_response(lambda r: '/api/presets/use' in r.url, timeout=40000) as got:
                    page.click(f'{DIALOG} button:has-text("Criar trabalho a partir do modelo")')
            assert got.value.status == 200, (got.value.status,
                                             page.inner_text(f'{DIALOG} .alert-box.err')[:300])
            page.wait_for_selector('#preset-work-panel .review-card', timeout=30000)
            text = page.inner_text(IDENTITY)
            assert 'estado instanciado' in text, text[:400]
            note('passo 9', f'POST /api/presets/use respondeu HTTP {got.value.status}; trabalho '
                            f'{WORK_ID} criado pelo formulário está "instanciado" no painel')
            shot(page, 'n4-08-criado.png', IDENTITY, contains='estado instanciado')

            with page.expect_response(lambda r: '/api/presets/validate' in r.url, timeout=40000) as got:
                page.click('#preset-btn-validate')
            assert got.value.status == 200, got.value.status
            wait_text(page, '#preset-validation-block', r'válida|contract is valid', 'passo 10')
            shot(page, 'n4-09-validar.png', '#preset-validation-block')

            page.wait_for_selector('#preset-work-panel .preset-scene-grid', timeout=25000)
            scenes = page.inner_text('#preset-work-panel .preset-scene-grid')
            for fname in ('demo-n4.png', 'recurso-a-n4.png', 'recurso-b-n4.png'):
                assert fname in scenes, f'{fname} nao aparece nas cenas'
            assert 'Uma tela por pessoa' in scenes, 'campo preenchido nao apareceu na previa das cenas'
            chips = page.evaluate("""() => {
                const hs = [...document.querySelectorAll('#preset-work-panel h2, #preset-work-panel h3')];
                const h = hs.find(x => /pr[ée]vias distinguidas/i.test(x.textContent));
                const nx = h && h.nextElementSibling;
                return nx ? (nx.innerText || nx.textContent).replace(/\\s+/g, ' ').trim().slice(0, 200)
                          : '<<sem secao>> ' + hs.map(x => x.textContent.trim()).join('|').slice(0, 200);
            }""")
            assert chips.strip(), 'área de prévias sem conteúdo'
            note('passo 11', f'visualização confirmada: cenas com as três capturas obrigatórias, título '
                             f'presente e rótulos de prévia "{chips[:60]}"')
            shot(page, 'n4-10-visualizar.png', '#preset-work-panel .preset-scene-grid',
                 contains='demo-n4.png')

            page.fill('#preset-field-hook-titulo', 'Duas telas por dia')
            with page.expect_response(lambda r: '/api/presets/save' in r.url, timeout=40000) as got:
                page.click('#preset-work-panel button:has-text("Salvar alterações")')
            assert got.value.status == 200, got.value.status
            assert not page.query_selector('.preset-save-error'), 'salvamento legítimo virou erro'
            wait_text(page, IDENTITY, r'estado regravado.*revis[ãa]o 2', 'passo 12')
            note('passo 12', f'POST /api/presets/save respondeu HTTP {got.value.status}; cartão traz '
                             '"estado regravado" e revisão 2')
            shot(page, 'n4-11-salvo.png', IDENTITY, contains='revisão 2')
            browser.close()

        # ---- servidor reiniciado de verdade: reabertura sem memoria de tela ----
        studio.close()
        httpd.shutdown()
        httpd.server_close()
        httpd2, studio2 = video_studio.make_server(ROOT, port)
        threading.Thread(target=httpd2.serve_forever, daemon=True).start()
        declare('servidor reiniciado dentro da prova (duas chamadas a video_studio.make_server) para '
                'testar a reabertura — nenhuma edição de arquivo interno do trabalho')

        with sync_playwright() as pw:
            browser = pw.chromium.launch(args=['--disable-gpu'])
            page = browser.new_page(viewport={'width': 1500, 'height': 1000})
            watch(page)
            page.goto(base + '/', wait_until='load', timeout=60000)
            open_area(page, '#mode-presets-btn', 'mode-presets', '#preset-cards .review-card')
            page.wait_for_selector('#preset-work-select', timeout=25000)
            page.select_option('#preset-work-select', WORK_ID)
            page.wait_for_selector(IDENTITY, timeout=30000)
            assert page.input_value('#preset-field-hook-titulo') == 'Duas telas por dia'
            assert page.input_value('#preset-slot-captura-principal').endswith('demo-n4.png')
            assert page.input_value('#preset-panel-narr-s1-abertura') == NARRACAO[0]
            assert 'conforme o registro' in page.inner_text(IDENTITY)
            note('passo 13', 'reaberto após o reinício: título, mídia e narração voltam gravados e a '
                             'identidade declara o arquivo conforme o registro')
            shot(page, 'n4-12-reaberto.png', IDENTITY, contains='conforme o registro')

            panel = page.inner_text('#preset-work-panel')
            low = panel.lower()
            assert 'fila-de-producao' in low, panel[-600:]
            assert 'allowlist' in low, 'bloqueio da allowlist nao declarado'
            assert not page.query_selector('#preset-work-panel button:has-text("Exportar agora")'), \
                'a área de modelos ofereceu render direto'
            note('passo 14', 'cartão de exportação declara saída pela Fila de Produção e o bloqueio da '
                             'allowlist; nenhum botão de render na área de modelos')
            shot(page, 'n4-13-exportar.png',
                 '#preset-work-panel .review-card:has-text("allowlist")', contains='allowlist')
            page.click('#preset-work-panel button:has-text("Ir para a Fila de Produção")')
            page.wait_for_function("() => !document.getElementById('mode-queue').hidden", timeout=25000)
            page.wait_for_timeout(1500)
            qopts = page.evaluate("() => Array.from(document.querySelectorAll('#q-filter-work option'))"
                                  ".map(o => o.value)")
            qval = page.input_value('#q-filter-work')
            counts = ' '.join(page.inner_text('#queue-counts-bar').split())
            assert not any(WORK_ID == (o or '') for o in qopts) or qval == WORK_ID, (qval, qopts)
            note('passo 15', f'o clique levou à Fila de Produção (barra: "{counts[:110]}"); filtro ficou '
                             f'em {qval!r} entre {len(qopts)} opção(ões) de trabalho — um trabalho sem '
                             'tentativa na fila não tem opção e o filtro não se aplica')
            assert 'concluíd' not in counts.lower() or WORK_ID not in str(qopts), counts
            shot(page, 'n4-14-fila.png')
            browser.close()

        # ---- conferir arquivos (so verificacao, nunca motor do fluxo) ----
        final = k._http_json(f'{base}/api/works/preset?workId={WORK_ID}')
        idt = final['identity']
        assert idt['revision'] == 2, idt
        assert idt['matches'] is True, idt
        assert [h['action'] for h in idt['history']] == ['criado', 'editado'], idt['history']
        assert final['instance']['values']['hook-titulo'] == 'Duas telas por dia', final['instance']
        assert final['instance']['values']['cta-encerramento'] == CAMPO['cta-encerramento']
        bound = {s['slotId']: s for sc in final['scenes'] for s in (sc.get('slots') or [])}
        assert all(bound[s]['path'].endswith(f) for s, f in [
            ('captura-principal', 'demo-n4.png'), ('captura-recurso-a', 'recurso-a-n4.png'),
            ('captura-recurso-b', 'recurso-b-n4.png'), ('selo-encerramento', 'selo-n4.png')]), bound
        note('passo 16', f'disco confere: revisão {idt["revision"]}, digest '
                         f'{idt["manifestSha256"][:12]}… batendo com o arquivo, histórico criado+editado '
                         'e os 4 espaços amarrados às capturas')

        work_abs = render_local.fs_path(os.path.join(WORKS, WORK_ID))
        leftovers = [f for _, _, fs in os.walk(work_abs) for f in fs if 'preset-instance.next' in f]
        assert not leftovers, leftovers
        txts = [f for f in os.listdir(work_abs) if f.endswith('.txt')]
        mp4 = [os.path.join(dp, f) for dp, _, fs in os.walk(work_abs) for f in fs
               if f.endswith(('.mp4', '.mov', '.webm'))]
        audio = [os.path.join(dp, f) for dp, _, fs in os.walk(work_abs) for f in fs
                 if f.endswith(('.mp3', '.wav', '.aac', '.m4a', '.srt'))]
        assert not mp4, f'render não autorizado apareceu: {mp4}'
        assert not audio, f'VIDEO CLEAN violado: {audio}'
        assert txts, 'sem roteiro de narração em TXT separado'
        note('passo 17', f'nenhum .next sobrando, nenhum vídeo ou áudio produzido, narração em TXT '
                         f'separado ({txts[0]}) — VIDEO CLEAN preservado')

        errors = [ln for ln in console_lines if ln.startswith('error') or ln.startswith('pageerror')]
        unexpected = [ln for ln in errors if not ('favicon' in ln
                     or ('Failed to load resource' in ln and 'status of 4' in ln))]
        pageerror = [ln for ln in console_lines if ln.startswith('pageerror')]
        dump_console(port)
        print('console-errors:', json.dumps(errors, ensure_ascii=False)[:600])
        assert not unexpected, unexpected
        assert not pageerror, pageerror
        note('console', f'{len(console_lines)} linhas capturadas, {len(errors)} de erro aguardado de '
                        f'recurso HTTP 4xx, zero pageerror')

        os.makedirs(RUNS, exist_ok=True)
        with open(os.path.join(RUNS, 'n4-navegador.json'), 'w', encoding='utf-8', newline='\n') as fh:
            json.dump({'passos': report, 'intervenções': interventions, 'chamadas': calls},
                      fh, ensure_ascii=False, indent=2)
        print('intervenções técnicas:', json.dumps(interventions, ensure_ascii=False, indent=1))
        print('studio-preset-flow N.4 UI proof ok')
        return 0
    finally:
        if console_lines:
            dump_console(port)
        for srv, http in ((studio, httpd), (studio2, httpd2)):
            try:
                if http is not None:
                    srv.close()
                    http.shutdown()
                    http.server_close()
            except OSError:
                pass
        shutil.rmtree(os.path.join(WORKS, DONOR_ID), ignore_errors=True)
        shutil.rmtree(os.path.join(WORKS, WORK_ID), ignore_errors=True)
        if os.path.isfile(free_abs):
            os.remove(free_abs)
        if proj_created and not proj_pre:
            os.remove(proj_abs)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--port', type=int, default=8820)
    raise SystemExit(main(parser.parse_args().port))
