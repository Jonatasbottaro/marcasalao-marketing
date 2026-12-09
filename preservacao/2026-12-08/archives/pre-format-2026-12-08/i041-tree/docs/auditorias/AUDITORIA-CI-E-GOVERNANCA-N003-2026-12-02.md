# Auditoria de CI, cadeia de suprimentos e higiene de `.workspace` — N-003 CP-08

Data: 2026-12-02. Branch: `codex/n003-operational-readiness` (empilhada sobre a base da
PR #40). Método: inventário direto dos workflows e do índice do Git, mais as correções
mínimas listadas em §1. Nenhuma proteção de branch, segredo ou cobrança foi tocada.

## 1. Reforços aplicados nesta branch

| Workflow | Antes | Agora |
| --- | --- | --- |
| `hyperframes-validation.yml` | `timeout-minutes: 45`, `permissions: contents: read` | inalterado |
| `local-render-validation.yml` | sem timeout, `contents: read` | `timeout-minutes: 45` |
| `platform-validation.yml` | sem timeout, `contents: read` | `timeout-minutes: 30` |
| `studio-frontend-ci.yml` | sem timeout, `contents: read` | `timeout-minutes: 20` |
| `temporal-pilot-ci.yml` | `timeout-minutes: 15`, `contents: read` | inalterado |
| `video-preview.yml` | **sem `permissions:` e sem timeout** | `permissions: contents: read` + `actions: write`, `timeout-minutes: 15` |

Verificação por `grep -H timeout-minutes` e contagem de blocos `permissions:` nos seis
arquivos: 6/6 com teto de tempo e 6/6 com escopo explícito. O `actions: write` do
`video-preview.yml` é o mínimo real do job (checkout lê o conteúdo, `upload-artifact` grava o
artefato); os demais continuam só com leitura.

Gatilhos, passos e comandos não mudaram. A linha correspondente em
`docs/governanca/CI-E-PRS.md` foi atualizada — inclusive a anotação antiga "Sem bloco
`permissions:`", que ficou falsa com esta correção.

## 2. Pendências que exigem decisão humana

### 2.1 Actions por tag mutável, não por SHA

Contagem exata nos workflows deste branch:

| Referência | Ocorrências |
| --- | --- |
| `actions/checkout@v4` | 6 |
| `actions/setup-node@v4` | 5 |
| `FedericoCarboni/setup-ffmpeg@v2` | 4 |
| `actions/upload-artifact@v4` | 3 |
| `actions/setup-python@v5` | 3 |

21 chamadas, 5 actions distintas, **0 pinadas por SHA**. Uma tag `@v4` resolve para um commit
diferente a cada lançamento, então o gate pode executar código novo sem nenhuma alteração
rastreável no repositório. A de terceiros (`FedericoCarboni/setup-ffmpeg`) é a de maior
superfície.

Pinar por SHA é mudança de política de manutenção (exige renovação periódica ou
dependabot/config atualizações), por isso não foi feita aqui.

### 2.2 FFmpeg baixado sem digest comparado

`tools/bootstrap_ffmpeg.py` calcula o SHA-256 do arquivo baixado e o registra no manifesto
(`"sha256": sha`, linha ~312), mas `_download` (linhas ~153-180) **nunca compara** o digest com
um valor pinado, e `_verify_zip` confere apenas o CRC interno do ZIP. Resultado: integridade
contra corrupção local é verificada; integridade contra troca do binário na origem não. Um
pin por release exige o digest oficial do fornecedor — decisão do titular, não aplicada.

### 2.3 19 arquivos versionados dentro de `.workspace/`

`git ls-files .workspace` devolve 19 caminhos (2.261 linhas), todos em
`.workspace/devlogs/`. Isso colide com a regra permanente do AGENTS.md: `.workspace/` é local
por desenho, ignorada pelo Git e **não sincroniza** entre estações — um arquivo necessário em
outra máquina não pode viver só lá. `docs/README.md:132` ainda apresenta esse diretório como
histórico, o que preserva a contradição em vez de resolvê-la.

Duas saídas consistentes, ambas com efeito em histórico de repositório: mover para
`docs/historico/devlogs/` (mantém o conteúdo, remove a violação) ou deixar de rastrear
permanecendo cópia fora do Git. Não decidido nesta missão.

## 3. Invariantes conferidos

- Nenhum `.mp4`/`.wav` rastreado (`git ls-files` → 0), que é o invariante que o gate local
  reafirma no fim.
- Fora de `.workspace/devlogs/`, não há outro arquivo versionado dentro de `.workspace/`.
- `enforce_admins` permanece ativo conforme registrado em `docs/governanca/CI-E-PRS.md:251`;
  nada em branch protection foi alterado.
- O gate de navegador do Studio agora inclui a matriz responsiva de 7 larguras × 3 abas como
  asserção, com as ocorrências agregadas (detalhes em
  `AUDITORIA-RESPONSIVIDADE-E-ACESSIBILIDADE-STUDIO-N003-2026-12-02.md`).

## 4. Limites

Nenhum workflow foi executado aqui; a verificação é estática (estrutura, escopos e tetos) mais
os gates locais citados. Não foi feita revisão de dependências de terceiros além do inventário
de licenças da N-001, nem análise de segredos expostos, nem teste de renovação de pinos.
