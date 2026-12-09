# 12 — Estratégia de testes (ETAPA T)

Gerado em 2026-12-08T03:46Z. Base de execução: `main` @ `7f1c7ffd9d197e380c6a77a239a1a234d18bda57`,
checkout sujo, máquina `Escritorio`. Todos os números abaixo vieram de arquivo de evidência gravado
em [evidencias/](file:///C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/logs/qoder-finalization/evidencias)
e relidos nesta sessão — nenhum valor é herdado de documento.

## 1. Comandos oficiais existentes

A superfície real de [tools/run_tests.py](file:///C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/tools/run_tests.py#L323)
é `--smoke | --fast | --render | --all` (grupo mutuamente exclusivo) mais `--json` e `--root`.
`--fast` é o modo padrão; `--all` = `fast + render`; `--render` executa render via FFmpeg.
**Não inventei comando**: os quatro abaixo são os que a missão lista e os que o parser aceita.

| # | comando | exit | casos aprovados | falhas | erros | skips | módulos | duração | evidência |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T1 | `python tools/run_tests.py --smoke --json` | 0 | **388/388** | 0 | 0 | **0** | 25 | 95,789 s | `t-smoke-main.json` (03:31:31Z) |
| T2 | `python tools/run_tests.py --fast --json` | 0 | **456/456** | 0 | 0 | **0** | 29 | 379,628 s | `t-fast-main.json` (03:38:00Z) |
| T3 | `python tools/video_studio.py --check --json` | 0 | `ready: true`, 5/5 itens | — | — | — | — | <5 s | `t-video-studio-check.json` (03:42:55Z) |
| T4 | `python tools/release_check.py --json` | **1** | 4 de 9 gates | 1 gate reprovado | — | 4 gates **não avaliados** | 9 gates | 47 s | `t-release-check.json` (03:43:42Z) |
| T4b | `python tools/workspace_doctor.py --check --json` | **1** | 2/4 seções | 8 erros | — | — | — | ~10 s | `t-workspace-doctor.json` (03:44:20Z) |

Módulos ≠ casos, conforme exige a missão: T1 = 25 módulos / 388 casos; T2 = 29 módulos / 456 casos.
Os 4 módulos extras do `--fast` sobre o `--smoke` são os contratos pesados
(`test_studio_astryx_frontend`, `test_tenant_scaffolder`, `test_workspace_doctor`, `test_workspace_doctor_repair`).

**Nenhum skip impeditivo foi aceito como aprovação:** T1 e T2 reportam `skipped: 0` **[medido]**.
Isso difere da medição feita na worktree `r42` (555 casos, 3 pulados) registrada em
[12-RELATORIO-FINDINGS.md](file:///C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/logs/qoder-context/12-RELATORIO-FINDINGS.md)
— as duas coisas são bases diferentes (main 7f1c7ff vs `1b2cdbe`), não uma contradição a resolver.

## 2. Separação exigida: produto × infraestrutura de teste

**Falha de infraestrutura/gate (não é defeito do produto):**

- T4 reprovou **no gate 5 (`workspace_doctor`)** e o laço de
  [tools/release_check.py:333-367](file:///C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/tools/release_check.py#L333)
  faz `break` no primeiro `GateError`: `release_audit`, `bundling`, `unit_tests` e `e2e` **nunca rodaram**.
  O produto não foi provado nem desaprovado por esses quatro gates. Registro como **Q06-F06**.
- T4b: 8 erros `MIDIA_ORFA` + 87 avisos. Denominador medido: 84 mídias declaradas em manifestos ativos,
  **0 verificadas**, 84 ausentes, 8 órfãs, 8 não declaradas. Os 84 avisos são estruturais (mídia não é
  versionada); os 8 erros são dívida real de rastreabilidade de entrega (`operacao-resultado-23/24`).
  Registro como **Q06-F05**.

**Falha de produto:** **zero** em T1, T2 (456+388 casos, 0 falhas, 0 erros) **[medido]**. O único sinal
de produto fora dos testes vem de T3:

- T3 devolve `ready: true` mas **`frontendBuild.ok: false`** — falta
  `tools/studio/frontend/dist/.vite/manifest.json` **[medido]**. Tradução operacional: na main esta
  estação cadastra projeto e produz vídeo/carrossel/motion pelo backend verificado, mas a interface do
  Studio não serve até `--prepare` reconstruir o frontend. Isso afeta diretamente a jornada de 20 passos
  da ETAPA S e é motivo pelo qual N.4 não é homologável só com prova de código.

## 3. Ambiente medido

| item | valor |
| --- | --- |
| Python | 3.15.2 (tags/v3.15.2:5e58eaa, MSC v.1951 64 bit AMD64) |
| Node (sistema) | v26.13.1 em `C:\Program Files\nodejs\node.EXE` |
| Node (harness) | v24.22.1 — dois runtimes distintos na mesma estação **[medido]** |
| FFmpeg / FFprobe | 9.1-essentials_build, **portátil** dentro de `<RAIZ>/.workspace/tools/ffmpeg/` |
| Git | 2.52.0.windows.1 |
| OS | Windows 10.0.26200 x64, shell Git Bash |
| suíte de contexto do candidato | 42/42 verde (`CTX-01..20`, `H-01..17`, `R-01..05`) **[medido]** |

## 4. Estratégia recomendada (com custo medido, não estimado)

1. **Pré-commit local:** T1 (`--smoke`, 96 s, 388 casos). Custo baixo, cobre o checklist citado no
   próprio parser.
2. **Portão de merge/PR e todo tick de automação:** T2 (`--fast`, 380 s, 456 casos). É o único modo que
   roda os contratos; o `--smoke` **não** os roda — quem usar smoke como gate de merge abre buraco.
3. **Antes de abrir o Studio ou tentar jornada visual:** T3 (`--check`, segundos). Barato o bastante para
   ser obrigatório; hoje ele é o único que avisa do `frontendBuild` ausente.
4. **Candidato de release:** T4, mas **só depois** de corrigir o curto-circuito (Q06-F06) ou de rodar os
   4 gates restantes manualmente — do contrário "4/9" será lido como avaliação completa.
5. **Render (`--render` / `--all`): não executado nesta missão** **[medido: 0 execuções]**. Exige
   autorização correspondente (§4 proíbe render real dependente de autorização do titular), e a política
   VIDEO CLEAN continua exigindo exportação muda (`-an`) com narração em TXT separado.
6. **Regra contra regressão de contagem:** todo número de teste em documento deve nascer com
   `comando + data UTC + sha da base + arquivo de evidência`, exatamente o formato desta tabela.
   Isso fecha a classe de defeito de Q05-F10, que é o motivo pelo qual este documento existe.

## 5. Limites do que foi provado aqui

- As medições valem para a **main `7f1c7ff` suja**, não para `feat/r42-presets-comerciais` nem para
  `origin/main` (252 commits à frente da main local).
- Zero testes de render, zero testes de navegador, zero consumo de API paga **[medido: nenhum processo
  de render ou servidor iniciado por esta missão]**.
- A suíte do candidato de continuidade (42/42) cobre o **mecanismo auxiliar**, não o produto.
