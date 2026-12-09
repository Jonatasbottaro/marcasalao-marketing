"""Abre a PR da consolidacao documental usando a API REST do GitHub."""
import json
import subprocess
import urllib.request

RAIZ = r"<RAIZ>"
REPO = "Jonatasbottaro/marcasalao-marketing"
HEAD = "docs/consolidacao-final-2026-12-09"
BASE = "main"
HEAD_SHA = "3f9359a6c088fe5cea4cd5380bb1355efdb957ac"
BASE_SHA = "b8156c7b9e8bd73601ae3dae0cad398fd5b65f99"


def token():
    p = subprocess.run(["git", "-C", RAIZ, "credential", "fill"],
                       input=b"protocol=https\nhost=github.com\n\n", capture_output=True)
    for linha in p.stdout.decode(errors="replace").split("\n"):
        if linha.startswith("password="):
            return linha.split("=", 1)[1].strip()
    raise SystemExit("token nao encontrado em git credential fill")


def api(metodo, caminho, dados=None):
    req = urllib.request.Request(
        "https://api.github.com" + caminho,
        data=json.dumps(dados).encode("utf-8") if dados is not None else None,
        method=metodo,
        headers={
            "Authorization": "Bearer " + token(),
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "mkt-backup-01b",
        },
    )
    with urllib.request.urlopen(req) as r:
        return json.loads(r.read().decode("utf-8"))


CORPO = """# Pull Request — marcasalao-marketing

## 1. Resumo e objetivo

- O que muda e por quê: registra nos documentos canônicos de continuidade o estado final da
  missão **MKT-BACKUP-01B** (main `b8156c7b`, merge da PR #61) e publica o dossiê sanitizado da
  missão em `docs/operacao/MKT-BACKUP-01/`. É **exclusivamente documentação**: nenhum código,
  configuração, schema, workflow ou ferramenta foi alterado.
- Frente afetada: [x] Documentação/Governança
- Autorização relacionada: PROMPT MASTER MKT-BACKUP-01B §10 e §32 (atualizar os documentos
  canônicos e publicar os relatórios permanentes em branch remota apropriada).

## 2. Conformidade com regras permanentes

- [x] Nenhum arquivo criado ou mantido fora de `<RAIZ>` (`git rev-parse --show-toplevel`);
      auxiliares somente em `<RAIZ>/.workspace/tmp/mktbackup/`.
- [x] N/A — PR sem vídeo; nenhuma composição, render ou mídia foi tocada.
- [x] `autoPublish: false` — nada publica, agenda ou cria rascunho remoto. Esta PR não autoriza
      publicação de campanha, agendamento, deploy nem formatação.
- [x] N/A — nenhum relatório, métrica ou benchmark por tenant foi produzido.
- [x] Nenhum caminho absoluto de estação introduzido: varredura dos 12 arquivos estagiados
      encontrou **0 ocorrências** de `C:/Users`, `C:\\Users` e das três formas da raiz da estação.
- [x] Nenhuma credencial, token, cookie ou dado pessoal **adicionado**: varredura encontrou
      0 endereços de e-mail não mascarados (as cópias do dossiê são sanitizadas). A exposição de
      dados pessoais **pré-existente** no repositório está registrada como pendência do titular
      em `11-PENDENCIAS-FORMATACAO.md` e não foi introduzida aqui.
- [x] Conteúdo editorial não alterado; **registros históricos não reescritos**: as seções BK-001
      e anteriores permanecem intactas, inclusive a contagem de 13 refs `backup/*`, correta para
      08/12/2026.

## 3. Sincronização documental obrigatória

- [x] `docs/contexto/ESTADO-ATUAL.md` — seção BK-002 no topo + cabeçalho re-pinado para `b8156c7b`.
- [x] `docs/contexto/PROXIMOS-PASSOS.md` — fila BK-002 no topo + base re-pinada.
- [x] `docs/contexto/HANDOFF.md` — seção BK-002 no topo.
- [x] `docs/governanca/MAPA-DOCUMENTAL.md` — adendo 17 com o dossiê e as correções de contagem.
- [x] `docs/operacao/RESTAURACAO-POS-FORMATACAO.md` — 14 refs `backup/*`, main vigente, ponta real
      de `feat/r42-presets-comerciais` (`1b2cdbe`) e seção de atualização de 09/12/2026.
- [x] N/A — nenhum schema, exemplo, fixture, README de ferramenta ou guia de `tools/`/`platform/`
      foi tocado por esta PR.
- [x] Links relativos conferidos: os caminhos `../operacao/…`, `../../contexto/…` e
      `../planejamento/…` resolvem a partir de `docs/contexto/` e `docs/operacao/`.

## 4. Verificações executadas (evidência literal)

PR documental puro: **nenhum teste de projeto foi executado nesta estação**. O checkout principal
desta estação está 254 commits atrás do remoto e com 3 arquivos modificados (`tools/render_local.py`
entre eles), e por decisão do titular **não** foi atualizado — rodar `release_check.py` ou as
suítes aqui mediria um estado que não é o da `main`. A evidência de gate é a CI da head.

- [x] N/A — `python tools/release_check.py` (não executado; ver acima)
- [x] N/A — `python tools/verify_egm_install.py` (não executado; ver acima)
- [x] N/A — `python tools/tenant_validator.py --all --json` (não executado; ver acima)
- [x] N/A — `python tools/workspace_doctor.py --check` (não executado; ver acima)
- [x] N/A — nenhum teste específico: a mudança não toca código
- [x] Gates de render/CI acompanhados no SHA do PR: a CI desta head é o gate; o merge só ocorre
      com todos os checks concluídos em `success`/`skipped`/`neutral` e com a base igual à `main`
      no momento do merge.
- [x] Confirmado que a alteração é somente documentação e que as contagens citadas foram
      conferidas por leitura, com base indicada:

```
base   : b8156c7b9e8bd73601ae3dae0cad398fd5b65f99  (origin/main)
head   : 3f9359a6c088fe5cea4cd5380bb1355efdb957ac
tree   : 4e3afec44fdf3f9ec64e94ea86e89d2b8c314b80
arquivos: 12 | +871 / -16
publicacao: git ls-remote -> 3f9359a6…  refs/heads/docs/consolidacao-final-2026-12-09  (SINCRONIZADA)
```

Contagens conferidas por medição nesta estação, contra `origin/main` já em `b8156c7b`:
14 refs `backup/*` (clone de recuperação + `git ls-remote`); 65 commits acima da main em
`feat/hf-first-01-studio-functional` e 50 em `feat/r42-presets-comerciais`; blobs idênticos entre
`main` e `feat/hf-first-01-studio-functional` para `docs/INICIO-AQUI.md` (`53cce522`),
`docs/decisoes/MKT-VIDEO-004-hyperframes-first-video-studio.md` (`0bca6d44`) e
`docs/planejamento/FINALIZACAO-HYPERFRAMES-FIRST.md` (`83d68b82`);
`platform/src/preset-media-verify.ts` **não** existe na `main`.

## 5. Riscos e limitações

- Esta PR **não** verifica nem autoriza: formatação do computador, publicação ou agendamento de
  campanha, deploy, reativação de automações, merge de código não homologado, exclusão de
  branches/worktrees ou reescrita de histórico remoto.
- Não altera a proteção de `main` (sem *required status checks* e sem *required reviews*).
- Não resolve a exposição de dados pessoais pré-existente, nem a deploy key com escrita, nem a
  ausência de destino externo para o pacote de backup.
- Pendências do titular: (a) destino externo do pacote
  `<RAIZ>/.workspace/archives/pacote-externo-2026-12-09/`; (b) remediação dos e-mails pessoais
  publicados; (c) deploy key `Hermes vps 02`; (d) proteção de `main`; (e) PRs #34 e #35 com CI
  vermelho; (f) PRs Draft #1, #31, #43, #44, #45, #51, #58, #59.

## 6. Handoff

- Base (branch + SHA completo): `main` @ `b8156c7b9e8bd73601ae3dae0cad398fd5b65f99`
- Worktree/isolamento utilizado: nenhum. O commit foi construído por *plumbing*
  (`hash-object` + `update-index --index-info` + `write-tree` + `commit-tree`) com índice
  temporário em `<RAIZ>/.workspace/tmp/mktbackup/`, sem `git add`, sem tocar HEAD nem o índice do
  checkout principal.
- Arquivos alterados (12): `docs/contexto/ESTADO-ATUAL.md`, `docs/contexto/HANDOFF.md`,
  `docs/contexto/PROXIMOS-PASSOS.md`, `docs/governanca/MAPA-DOCUMENTAL.md`,
  `docs/operacao/RESTAURACAO-POS-FORMATACAO.md`, `docs/operacao/MKT-BACKUP-01/README.md` e
  `docs/operacao/MKT-BACKUP-01/{06,07,08,09,10,11}-*.md`.
- Próxima ação segura após o merge: copiar o pacote externo para um destino autorizado e
  conferir `PACOTE.sha256` no destino. Enquanto isso não existir, o veredito permanece
  **GO PARCIAL — BACKUP INCOMPLETO**.
"""

pr = api("POST", "/repos/%s/pulls" % REPO, {
    "title": "docs(backup): consolidação final MKT-BACKUP-01B, dossiê e pacote externo",
    "head": HEAD,
    "base": BASE,
    "body": CORPO,
    "draft": False,
})
print(json.dumps({
    "numero": pr["number"],
    "url": pr["html_url"],
    "estado": pr["state"],
    "draft": pr["draft"],
    "base": pr["base"]["ref"],
    "baseSha": pr["base"]["sha"],
    "head": pr["head"]["ref"],
    "headSha": pr["head"]["sha"],
    "mergeable_state": pr.get("mergeable_state"),
    "commits": pr["commits"],
    "changed_files": pr["changed_files"],
    "additions": pr["additions"],
    "deletions": pr["deletions"],
    "criadoEm": pr["created_at"],
}, ensure_ascii=False, indent=2))

json.dump(pr, open(RAIZ + r"\.workspace\tmp\mktbackup\pr-consolidacao.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=2)
