# NS-001 HF v1.1 — revisão visual nativa HyperFrames

Operação **HF-007 — Refinamento Visual Nativo HyperFrames**.
Base: NS-001 HF v1 (PR #47, commit `58b3baf`). Entrega: NS-001 HF v1.1.

Status: **tecnicamente pronta para revisão editorial**. Draft PR dependent da Trilha B; sem merge,
sem publicação, sem agendamento, sem Postiz. Master VIDEO CLEAN (zero áudio).

> **Aprovação do titular — 02/12/2026.** Melhorias aprovadas. O ajuste do painel da cena 3
> (§13.2) fica **adiado para a v1.2**, fora do escopo desta entrega. A Draft PR será aberta
> quando houver credencial de `gh` autenticada nesta estação (§15).

---

## 1. Objetivo

Refinar a peça NS-001 (22 s, 1080×1920, 30 fps, 4 cenas) **dentro da arquitetura já aprovada**:
melhorar hierarquia tipográfica, uso da área vertical, tamanho e legibilidade das capturas de tela,
motion, transições, a cena de status, a leitura do filtro por profissional e o endcard/CTA — sem
alterar motor, contratos, roteiro, textos aprovados ou claims.

Restrições respeitadas: HyperFrames como motor de composição (MKT-VIDEO-003); FFmpeg apenas para
codificação/inspeção; zero áudio e zero legenda queimada (MKT-VIDEO-002); narração entregue em TXT
separado; nada de publicação/agendamento.

## 2. Baseline

| Item | Valor |
| --- | --- |
| Projeto | `renderers/hyperframes/compositions/marca-salao/ns001-hf-v1` (preservado, não alterado) |
| Base do repositório | `codex/hf006-hyperframes-production-consolidation` @ `68761d8` (contém `58b3baf`) |
| Master v1 | `execution-v1-942edda2…-primary-output.mp4` |
| SHA-256 | `ba79633b9f5dd558116d65e85c7da8140cb58b8706f5a14cebc6d28a7950dee6` |
| Tamanho | 1.982.232 bytes |
| ffprobe | H.264, 1080×1920, yuv420p, 30/1, 660 quadros, 22,000 s, 0 faixas de áudio |

O baseline foi **re-renderizado nesta operação** e reproduziu o mesmo SHA-256 do master arquivado,
o que estabelece o "antes" com prova de reprodutibilidade para aquela composição.

## 3. Diagnóstico (v1)

1. **Capturas em fatias**: as telas do sistema apareciam recortadas em tiras sobre o fundo menta, sem
   superfície que as apresentasse como evidência — a leitura ficava parecida com "print colado".
2. **Área vertical desperdiçada**: título no topo, evidência pequena e metade inferior vazia; a faixa
   segura de Shorts/Reels (288–1248) não era usada como área de composição.
3. **Colisão em status**: texto de apoio e evidência disputavam o mesmo espaço horizontal na cena 2.
4. **Filtro pouco compreensível**: o campo do profissional era destacado, mas não havia relação
   visível entre o campo e a informação ampliada (nome do profissional).
5. **CTA distante do monograma** no endcard, com o lockup espalhado verticalmente.
6. **Tipografia tímida**: título e números sem escala de leitura em tela de celular.

## 4. Melhorias por cena

Todas as medidas abaixo estão no CSS das composições versionadas em
`renderers/hyperframes/compositions/marca-salao/ns001-hf-v11/compositions/`.

### Cena 1 — Agenda organizada (0–6 s)

- Título em duas linhas a 104 px (top 300), dentro da faixa segura.
- **Painel-superfície de 940 px** (left 70) com margem interna de 20 px e cantos arredondados: a
  captura real passa a ser apresentada como evidência, não como recorte solto.
- Captura `agenda-semana.png` em 900×434 (1:1 com o arquivo), dentro de uma janela fixa de 900×596.
- **Rolagem real da captura** (`y: 0 → -294`, 2,55–3,05 s) até o cartão das 09:00, seguida do detalhe
  tipográfico (09:00 a 176 px, serviço a 54 px) em top 316.
- `.c1-tail` de 27 px no tom exato do cartão (`rgb(219,234,254)`) fecha o cartão com canto inferior
  arredondado, sem emenda visível durante a rolagem.

### Cena 2 — Confirmado e concluído (6–12 s)

- Painel de 940×700 em (70,400); dois cartões reais simultâneos (confirmado e concluído) com tint
  amostrado dos próprios assets (`rgb(221,235,254)` e `rgb(212,251,230)`).
- Etiquetas brancas com anel colorido **dentro do cartão**, alinhadas à direita (`right: 110`), o que
  elimina a colisão texto × evidência da v1.
- Etiquetas entram escalonadas (0,35 s e 1,55 s) e a nota de rodapé em 3,15 s — o estado é comparado
  lado a lado, sem sugerir alteração de status no sistema.
- Leitura sustentada sem movimento de câmera (ver §13).

### Cena 3 — Filtro por profissional (12–17 s)

- Dois enquadramentos da **mesma** captura: contexto (`filtros-agenda.png` 900×284) e ampliação
  (`filtro-detalhe.png` 880×147, 1:1).
- O derivado foi gerado por recorte da região 462,205 (400×67) e ampliação **LANCZOS 2,2×**, em vez de
  zoom CSS em bilinear — a comparação de nitidez está em `.workspace/tmp/hf007/detail-compare.png`.
- Anel de foco de 3 px no campo do profissional e conector vertical de 3×36 px em x=681 explicando a
  relação entre o campo e a ampliação (que mostra "Mariana Silva" com legibilidade de leitura).
- Título a 78 px em top 400; painel de 940×508 em (70,588); legenda a 28 px.

### Cena 4 — Endcard e CTA (17–22 s)

- Monograma e CTA do `endcard-v291.png` preservados; a banda do CTA (`top: 1010`) fica **1,18× mais
  próxima** do monograma, com aproximação discreta (`y: -22 → -44`, `scale 1.06 → 1.18`).
- Fade preto de 0,5 s preservado por política aprovada; nenhum texto novo, nenhum claim novo.

### Transições

Cortes secos com **primeiro quadro já composto** em todas as cenas: nenhum quadro vazio, nenhum fade
do nada. O único fade é o final, herdado da v1.

## 5. Recursos HyperFrames reutilizados

Nada de motor novo. Foram usados apenas os recursos já exercitados pela HF-006:

- `data-composition-src` para as quatro cenas, com slots em 0/6/12/17 s no `index.html`;
- timeline determinística com GSAP vendorizado (`vendor/gsap.min.js`), sem `setTimeout`, sem fontes
  remotas, sem rede;
- sidecars `.motion.json` por cena para o checker de movimento;
- `data-hold` para declarar leitura estática deliberada;
- `hyperframes check` como gate de layout, contraste, safe zone e motion;
- `tools/render_hyperframes.py` + adaptador nativo (`hf_adapter.mjs`) para materializar, checar,
  renderizar e empacotar o master com manifesto.

## 6. Assets e proveniência

`assets/provenance.json` (UTF-8 sem BOM) registra origem, operação e sha256 de cada arquivo.

| Arquivo | Origem | Uso |
| --- | --- | --- |
| `agenda-semana.png` (900×434) | captura do ambiente de demonstração | C1, rolagem real |
| `cartao-confirmado.png` (900×210) | captura | C2, estado confirmado |
| `cartao-concluido.png` (900×208) | captura | C2, estado concluído |
| `filtros-agenda.png` (900×284) | captura | C3, contexto |
| `filtro-detalhe.png` (880×147) | derivado LANCZOS 2,2× da região 462,205 (400×67) | C3, ampliação (sha `4c4c11cf…0bfb`) |
| `endcard-v291.png` (1080×1920) | endcard aprovado | C4 |

Nenhum asset foi sintetizado, redesenhado ou "corrigido" à mão: só recorte e reamostragem registrados.
Fontes Arimo (400/700) e GSAP seguem vendorizados, com licença.

## 7. Comandos

Worktree isolada: `.workspace/worktrees/ns001-hf-v11` (branch `codex/ns001-hf-v11-visual-refinement`).

```
# check de layout/motion/contraste
bash renderers/hyperframes/scripts/hf-project.sh \
  renderers/hyperframes/compositions/marca-salao/ns001-hf-v11 check

# master
python tools/render_hyperframes.py \
  --input tools/produce/examples/marca-salao-ns-001-hf-v11.video-request.json \
  --profile instagram-reels-video \
  --native-project renderers/hyperframes/compositions/marca-salao/ns001-hf-v11 \
  --workdir renderers/hyperframes/compositions/marca-salao/ns001-hf-v11 \
  --quality draft --output-dir <saida> --json

# hash do projeto nativo (usado na allowlist do tenant)
node -e "import('./renderers/hyperframes/adapter/native-project.mjs')"
```

Variáveis de ambiente usadas na estação: `HYPERFRAMES_TASK=hf007`,
`HYPERFRAMES_CHROME_SANDBOX=0`, `HYPERFRAMES_FFMPEG_PATH`/`HYPERFRAMES_FFPROBE_PATH`
(FFmpeg portátil em `.workspace/tools/ffmpeg`), `PRODUCER_BROWSER_GPU_MODE=software`.

## 8. Logs

Em `.workspace/logs/hf007/` (local, fora do Git):

- `check-v11-01.log` … `check-v11-09.log` — iterações do checker até 0 erros;
- `render-v11-01.log` … `render-v11-12.log` — renders completos;
- `test-security.log`, `test-smoke.log`, `test-python.log`, `test-python2.log`;
- `snap-01…08`, `probe-*`, `probe2-*` — inspeções rápidas de quadro e de determinismo.

## 9. Testes

| Suite | Comando | Resultado |
| --- | --- | --- |
| Contrato/segurança do adaptador | `node --test renderers/hyperframes/tests/security.test.mjs` | **18/18 pass** (inclui a regressão de EOL da HF-006) |
| Smoke do adaptador (compose + check + render + guardrails) | `bash renderers/hyperframes/tests/adapter-smoke.sh` | **PASS** (1080×1920, 14 s, 0 faixas de áudio; claim proibida aborta antes do render) |
| Contratos do tenant (schemas e allowlist) | `python -m unittest tools.tests.test_tenant_contracts -v` | **10/10 pass** (após o fix do pin, §13 item 7) |
| Guarda de rede (RIP-02) | `node --test renderers/hyperframes/tests/network-guard.test.mjs` | **5/5 pass** |
| Produção de vídeo | `python -m unittest discover -s tools/tests -p test_produce_video.py -v` | 21 pass, **4 falhas** (§13) |
| `hyperframes check` | ver §7 | **0 erros**, 1 aviso de lint, 3 avisos de safe zone, 9/9 contrastes AA |

Resultados obtidos já sobre a base rebaseada (`68761d8`), depois da correção de bytes
canônicos do vendor (§13, item 3).

**CI do PR #49.** Primeira execução (head `c583763`, run 46983034928): os seis checks falharam em
~1 s no passo «Contratos Python (schemas e tenants)» — `test_05b` fixa a allowlist exata do tenant
e o hash da v1.1 não estava previsto (§13, item 7). Corrigido em `32e7614`. Execuções seguintes
(runs 46996165629, 46996165658 e 47006588482/47006578172) e as dos commits de documentação que
vêm depois: **6/6 verdes em ubuntu e windows** em todos os heads, incluindo
«Validar contratos multi-tenant» — que roda `tools/tests/test_tenant_contracts.py` — e «Suíte
Python com render obrigatório», que roda `tools/tests/test*.py` inteiro com `REQUIRE_RENDER=1`.

`hyperframes check` — avisos aceitos e justificados:

- `duplicate_media_discovery_risk` (C4): a mídia do endcard é descoberta duas vezes pelo heurístico
  do checker; é o mesmo arquivo, sem duplicação no pacote.
- `outside_safe_zone` "TikTok right edge" em `#c1-caption`, `.c1-service` e `#c2-pill-b`: a peça é
  entregue para `instagram-reels-video`; esses elementos ficam dentro do limite de Reels/Shorts e
  apenas encostam na margem direita do recorte TikTok.
- `film_silent`: **esperado** por MKT-VIDEO-002 (peça sem áudio).

## 10. FFprobe

Master v1.1 (`render-11`):

```
codec_name=h264  codec_type=video  width=1080  height=1920  pix_fmt=yuv420p
r_frame_rate=30/1  nb_frames=660  duration=22.000000  size=959411  bit_rate=347539
faixas de áudio: 0
```

Requisitos do §14 conferidos: 22,0 s exatos, 1080×1920, 30 fps, H.264/yuv420p, 4 cenas, zero áudio,
`captionsMode: clean`, `autoPublish: false`.

## 11. Determinismo

Foi a parte mais custosa da operação e o resultado é **parcial**, com números:

1. **Conteúdo é determinístico.** Duas execuções independentes de snapshot nos mesmos 5 instantes
   (8,1 / 10,4 / 13,0 / 16,5 / 21,0 s) produzem PNGs com **hash idêntico** nas duas rodadas
   (`A48E99A2…`, `C229CCE4…`, `A5060D88…`, `B9FF640F…`). Isto é: layout, textos, cores, estados e CTA
   são os mesmos.
2. **O container não é bit a bit nesta estação.** Pares completos divergem apenas dentro dos painéis
   de evidência das cenas 1–3 (recorte espacial medido; a cena 4 sai idêntica):
   - `render-11` vs `render-12`: 342 de 660 quadros com diferença, mínimo de PSNR 52,8 dB
     (média 61,4 dB), diferença máxima por canal 40/255 e média 0,04/255 na região afetada;
   - a diferença **não é deslocamento** de imagem (teste de correlação com deslocamento de ±1 px
     piora o erro) e não altera nenhum pixel de texto.
3. **Causa identificada**: a rasterização das capturas recortadas (`overflow: hidden` + cantos +
   imagem deslocada) varia entre processos do Chrome. Levers testados, todos com o mesmo par de
   entrada: GPU automática, GPU forçada em software (`PRODUCER_BROWSER_GPU_MODE=software`), workers
   automáticos (7) e worker único (`--workers 1`, `PRODUCER_LOW_MEMORY_MODE=1`), promoção de camada
   (`will-change: transform`) e captura forçada por screenshot. Em recortes curtos (60 quadros) o par
   com software + 1 worker é bit a bit; em 660 quadros nenhuma combinação fechou bit a bit.
4. **Não haverá alegação de igualdade binária.** Os dois hashes estão registrados abaixo e o parecer
   é: conteúdo determinístico, bytes não reprodutíveis nesta estação.

| Execução | SHA-256 | Bytes |
| --- | --- | --- |
| v1.1 `render-11` (master entregue) | `74176ab1e700e511cc57b0fba380700d5ed46980243121c964b8bfd9d230b4c9` | 959.411 |
| v1.1 `render-12` (segunda execução) | `c6f52346632dae4684d252d1e59d5594d85e11a8108d9781e6d2dae7589d2d7a` | 960.804 |

Recomendação para a próxima operação: produzir o master em CI (imagem fixa, um único processo de
captura) e comparar hash lá, onde o raster é controlado; na estação, comparar conteúdo por hash de
snapshot + PSNR, como foi feito aqui.

## 12. Comparação

13 instantes equivalentes (abertura, detalhe da agenda, saída da cena 1, primeiro e segundo status,
saída da cena 2, contexto e ampliação do filtro, nome do profissional, saída da cena 3, entrada do
endcard, CTA e fade final) foram extraídos dos dois masters, montados lado a lado em 1080×960 e
reduzidos para prévia de celular (360×640). Material em `.workspace/tmp/hf007/gallery/`
(`v1/`, `v11/`, `compare/`, `phone/`, `storyboard/`).

O que a inspeção mostra:

- a evidência ocupa a faixa vertical útil nas três primeiras cenas, com legibilidade de texto de
  sistema na prévia de celular;
- o detalhe das 09:00 e o nome do profissional são legíveis a 360 px de largura;
- o CTA é identificável no primeiro segundo do endcard;
- não há corte em elemento de texto nem overflow visível.

## 13. Problemas restantes

1. **Determinismo bit a bit** do container: não fechado nesta estação (§11). O conteúdo é estável; os
   bytes variam na rasterização das capturas recortadas.
2. **Cena 3 tem ~1,4 s de painel parcialmente vazio** entre a entrada do contexto e a chegada da
   ampliação. Lido como antecipação na revisão; **adiado para a v1.2** por decisão do titular em
   02/12/2026 — não é bloqueio desta entrega.
3. **Bytes de JS vendorizado (ACH-01).** A base recebeu `b92c6e1`, que tornou canônicos os bytes do
   vendor da HF v1 e revelou que o hash nativo trata EOL como significativo. O mesmo defeito existia
   na HF v1.1: com `core.autocrlf=true` o blob ficava LF (hash `4cab6061…`) e o checkout Windows
   CRLF (hash `58e39301…`), o que reprovaria o gate em `ubuntu-latest`. Corrigido no commit
   `920e6ee`: regra `-text` para `ns001-hf-v11/vendor/*.js` e blob com os bytes revisados
   (72.935 bytes), preservando o hash já aprovado na allowlist.
4. **4 falhas em `test_produce_video`** (`DemoExampleTest.test_exemplo_multitrack_versionado`,
   `ExportRealTest.test_exporta_tres_destinos_de_um_pedido`,
   `ExportRealTest.test_reexporta_um_perfil_reutilizando_midia`,
   `FailureIsolationTest.test_midia_ausente_preserva_saida_anterior`): são fluxos Multitrack
   Hub/exportação que **não exercitam nenhum caminho da NS-001**; a falha é `FileNotFoundError` na
   resolução de entrada/mídia, e os mesmos comandos rodados à mão a partir do checkout principal
   concluem com sucesso. A causa aparente é o layout de dois checkouts (worktree aninhada em
   `.workspace` + checkout principal atrasado). **Não classifiquei como falha pré-existente com
   prova**, porque `git worktree add` do commit base falhou nesta estação ("Could not reset index
   file"); fica como verificação pendente em CI limpa. **Resolvido em CI limpa** (run 46996165658):
   o passo «Suíte Python com render obrigatório» executou `tools/tests/test*.py` com
   `REQUIRE_RENDER=1` em ubuntu e windows e passou — as quatro falhas são do layout de dois
   checkouts desta estação, não regressão da v1.1.
5. **Avisos de safe zone TikTok** (§9) aceitos por escopo de entrega (Reels). Se a peça for publicada
   em TikTok, os três elementos precisam de reenquadramento.
6. **`gh` sem autenticação** nesta estação: a PR #49 foi aberta pela integração GitHub, não por CLI.
   Base, head e checks foram conferidos pela API pública (`api.github.com`); os logs completos dos
   jobs exigem sessão autenticada, o que continua indisponível aqui.
7. **Pin da allowlist no teste de contratos.** `test_05b_hyperframes_native_project_policy_is_validated`
   compara a allowlist com uma lista literal de três hashes; ao acrescentar `58e39301…` o gate
   «Contratos Python (schemas e tenants)» passou a falhar em ubuntu e windows. O defeito só
   apareceu no CI porque essa suíte não estava no §9 — falha de cobertura do relatório, não do
   produto. Corrigido em `32e7614` (hash incluído com nota de origem): 10/10 local e verde no CI.

## 14. Decisões humanas

1. **Aprovado** (02/12/2026): melhorias da v1.1, incluindo a comparação simultânea dos dois estados
   na cena 2 e a leitura sustentada sem movimentos de câmera nas cenas 1–3.
2. **Resolvido** (02/12/2026): o ajuste do painel da cena 3 (§13, item 2) vai para a **v1.2**, não
   para esta entrega.
3. **Pendente**: aceitar a entrega com conteúdo determinístico e bytes não reprodutíveis (§11) ou
   exigir master produzido em CI antes de promover a peça como referência de qualidade.
4. **Pendente**: atualizar o índice `docs/README.md` com este relatório (não foi alterado aqui para
   não mexer em documento de arquitetura sem pedido).
5. **Resolvido** (02/12/2026): PR #49 aberta como Draft — base
   `codex/hf006-hyperframes-production-consolidation` @ `68761d8`, head
   `codex/ns001-hf-v11-visual-refinement`; 10 commits; CI 6/6 verde em ubuntu e windows.

## 15. Handoff

- **Raiz usada**: `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`.
- **Auxiliares**: `.workspace/worktrees/ns001-hf-v11` (worktree da operação),
  `.workspace/tmp/hf007/` (galeria, probes, scripts), `.workspace/logs/hf007/` (logs),
  `.workspace/tools/{gitbash,ffmpeg,gh}/` (ferramentas portáteis). Todos sob a raiz.
- **Branch**: `codex/ns001-hf-v11-visual-refinement`, criada de `58b3baf` e rebaseada sobre
  `68761d8` (tip atual do PR #47).
- **Commits**: composição, assets, sidecars de motion, pedido + allowlist, correção de bytes
  canônicos do vendor (ACH-01), documentação.
- **Não feito por decisão de escopo**: merge, push para `main`, publicação, agendamento, Postiz,
  alteração de PRs #46/#47, mudança de motor/contratos.
- **Master**: `render-11` (§11) com narração em `narration-pt-br.txt` (VIDEO CLEAN, sem áudio, sem
  legenda queimada).
