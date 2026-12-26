# Marca Salão Marketing

Repositório de marketing do Marca Salão, com fluxos também organizados para a Multitrack
Hub e um núcleo reutilizável de produção de conteúdo. **A documentação tem um ponto de
entrada central: [docs/README.md](docs/README.md).** Este README é apenas a apresentação
curta do repositório.

- Regras operacionais e autorizações: [AGENTS.md](AGENTS.md).
- Retomada em qualquer IDE ou estação: [docs/contexto/CONTINUIDADE-ENTRE-IDES.md](docs/contexto/CONTINUIDADE-ENTRE-IDES.md).
- Fluxo de marketing e política **VIDEO CLEAN** (vídeo limpo, narração separada): [WORKFLOW.md](WORKFLOW.md).
- Estado técnico verificado, backlog e retomada: [docs/contexto/](docs/contexto/README.md) e [docs/governanca/GESTAO-DE-MISSOES.md](docs/governanca/GESTAO-DE-MISSOES.md).
- Inventário e manutenção documental: [docs/governanca/](docs/governanca/MAPA-DOCUMENTAL.md).

## As frentes do projeto

1. **Fluxo editorial de campanhas** (`00-briefings/` a `06-validacao-destinos/`): evidência,
   briefing, hooks, roteiro, legendas, aprovação e mensuração.
2. **Fábrica multi-tenant** (`tenants/` + `tools/` + `schemas/`): contratos → render →
   pacotes → calendário → portal → gates, para N marcas sem alterar o motor.
3. **Motor audiovisual HyperFrames** (`renderers/hyperframes/`, versão pinada `0.10.70`):
   motor principal desde a decisão MKT-VIDEO-003, com adaptador, composições (incluindo
   presets V2 e V2 Compact sob governança R4.2), binding seguro de variáveis e slots de
   mídia, config e testes próprios; a fábrica permanece como orquestração e o FFmpeg como
   fallback. Migração documentada em
   [docs/migracao-hyperframes/](docs/migracao-hyperframes/README.md).
4. **Núcleo reutilizável** (`platform/`): contratos puros, validação e CLIs internas em
   TypeScript; e **orquestração experimental** (`orchestration/temporal/`), piloto local.
5. **Video Studio local** (`tools/video_studio.py` + `tools/studio/`): criação, revisão e
   entrega interativas com frontend Astryx (`Vite 8.4.4`, `@astryxdesign/core` e
   `@astryxdesign/theme-neutral` `0.7.29`), biblioteca de mídia, seleção de renderer e fila
   de produção persistente com binding dinâmico de mídia e logo (`studio_queue.py`).

As integrações de marca (ComfyUI/Postiz/Hermes) são uma camada à parte, com escopo e
estação próprios: [docs/hermes/README.md](docs/hermes/README.md). Mapa completo e fontes
canônicas por assunto: [docs/README.md](docs/README.md).

## Estrutura

- `00-briefings/` — briefings de campanha: dor, impacto, evidência e limites de promessa.
- `01-insta-stories/`, `02-reels-shorts/`, `02-hooks/`, `03-roteiros/`, `03-youtube-pdf/`,
  `04-legendas/` — conteúdo editorial e entregas por formato.
- `05-review-portal/` — portal estático de revisão humana (**gerado** por
  `tools/review_dashboard.py`).
- `05-mensuracao/`, `06-validacao-destinos/` — guias de mensuração e destinos (ensaios
  fictícios declarados).
- `schemas/`, `tenants/` — contratos multi-tenant (brand-kit, guardrails, fixtures, campanhas).
- `marcas/` — materiais e integrações específicas de Marca Salão e Multitrack Hub.
- `platform/` — núcleo TypeScript de contratos, validação e CLIs internas.
- `orchestration/temporal/` — piloto local de orquestração (sem deploy).
- `tools/` — fábrica Python, Video Studio local, render, pacotes, gates e auditorias.
- `docs/` — documentação canônica por assunto; `docs/auditorias/` — auditorias e consolidações.

## Fábrica de vídeo multi-tenant

Pipeline programático que transforma contratos JSON versionados em pacotes de vídeo para
publicação **manual**, para N marcas sem alterar o motor de render. Estrutura multi-tenant
com **5 tenants e 14 campanhas**, calendário de 7 semanas / 56 slots com
`statusEditorial: "aguardando_aprovacao_titular"`, **9 gates** no `release_check`,
**8 domínios** no `release_audit`, **7 lentes** no `editorial_qa` e contrato da suíte Python
verificado em `tools/tests/test_run_tests.py` (estado e números correntes em
[docs/contexto/ESTADO-ATUAL.md](docs/contexto/ESTADO-ATUAL.md)).
Cada campanha entrega MP4 1080×1920@30 (sem faixa de áudio quando o tenant proíbe), narração
TXT e, quando solicitada, legenda; storyboard, `manifest.json` com SHA-256 e
`derivatives.json`; o pacote social sai com `autoPublish: false`. **Nenhuma ferramenta da
fábrica publica, agenda ou cria rascunho nas redes.** Arquitetura, gates e manifests:
[docs/arquitetura-fabrica.md](docs/arquitetura-fabrica.md); rotina do titular:
[docs/guia-operacional-titular.md](docs/guia-operacional-titular.md).

| Tenant | Marca | Preset | Domínio | Áudio | Campanhas |
| --- | --- | --- | --- | --- | --- |
| `marca-salao` | Marca Salão | `saas-demo` | marcasalao.com.br | Proibido (`-an`) | 2 |
| `multitrack-hub` | Multitrack Hub | `shorts-completo` | multitrackhub.com.br | Permitido (opcional) | 4 |
| `meu-salao` | Meu Salão | `saas-demo` | meusalao.com.br | Proibido | 3 |
| `estudio-flow` | Estúdio Flow | `saas-demo` | estudioflow.com.br | Proibido | 2 |
| `clinica-vital` | Clínica Vital | `saas-demo` | clinicavital.com.br | Proibido | 3 |

Verificação de release em um comando (orquestra os 9 gates; não publica nada):

```bash
python tools/release_check.py            # todos os gates oficiais
python tools/release_check.py --skip-ts  # quando platform/ já foi compilado
python tools/release_check.py --json     # relatório JSON no stdout
```

## Video Studio local e produção por entrada única

Painel HTTP somente em `127.0.0.1` para criar, revisar, retomar e exportar Vídeo, Carrossel
e Motion, com biblioteca de mídia por trabalho, fila de produção persistente, revisão
editorial por versão e pacote ZIP verificado por SHA-256. Capturas de tela (`screen-capture`)
para os slots de presets vêm do app em modo demo no repositório irmão (ex.: `../Salao02` +
Playwright para `marca-salao`), conforme o padrão multi-plataforma em [WORKFLOW.md](WORKFLOW.md).
Guia canônico (CLI, painel,
multiformato, cortes, Motion, biblioteca, ZIP, adaptadores e configuração Gemini):
[tools/produce/README.md](tools/produce/README.md). Render local e limites de determinismo:
[tools/render/README.md](tools/render/README.md).

```bash
python tools/video_studio.py --check
python tools/video_studio.py --port 8765   # abra http://127.0.0.1:8765
```

O `--check` responde em duas camadas: `items` (os 5 pré-requisitos que travam o painel) e `advisories`
(versões e ferramentas que o painel tolera mas declara como não suportados) — `ready` deriva só de
`items`. Para montar uma estação do zero, ou rodar numa worktree sem junction de FFmpeg, use a seção
"Runbook de ambiente" de [docs/guia-painel-video-studio.md](docs/guia-painel-video-studio.md).

Matriz de formatos comprovada por render real + FFprobe + navegador nos aceites de
14/11/2026 (registro histórico em
[docs/historico/2026-11-14-exportacao-multiformato-aceite.md](docs/historico/2026-11-14-exportacao-multiformato-aceite.md);
não reexecutada nesta consolidação):

| Módulo | Perfil | Geometria | FPS | Áudio |
| --- | --- | --- | --- | --- |
| Vídeo | `instagram-reels-video`, `facebook-reels-video`, `youtube-shorts` | 1080×1920 (9:16) | 30 | 0 faixas |
| Vídeo | `youtube-video-horizontal` | 1920×1080 (16:9) | 30 | 0 faixas |
| Carrossel | `instagram-feed-image-square`, `facebook-feed-image-square` | 1080×1080 (1:1) | — | — |
| Carrossel | `instagram-feed-image-portrait`, `facebook-feed-image-portrait` | 1080×1350 (4:5) | — | — |
| Motion | perfis de vídeo 9:16 | 1080×1920 | 30 | 0 faixas (horizontal bloqueado com diagnóstico) |

## Editorial, integrações e demonstração

- Fluxo editorial: [00-briefings/README.md](00-briefings/README.md) → hooks → roteiros →
  legendas → aprovação do titular → publicação manual → mensuração.
- Integrações de marca (ComfyUI/Postiz/Hermes), com guard de proveniência e escopo por
  estação: [docs/hermes/README.md](docs/hermes/README.md) e
  [marcas/marcasalao/comfyui/README.md](marcas/marcasalao/comfyui/README.md).
- Demonstração: https://marcasalao.com.br/gestor — credenciais **não** ficam neste
  repositório; solicite acesso ao responsável.
- Ferramentas de apoio: CapCut, Drift (https://cutwire.org/drift), FFmpeg.

## Padrão de entrega

Política vigente **VIDEO CLEAN** (decisão MKT-VIDEO-002, 26/11/2026): vídeo sem nenhuma faixa de
áudio, **sem legendas narrativas queimadas** e **sem SRT por padrão** — legenda só mediante
solicitação expressa. Entregar sempre o roteiro de narração em TXT separado em `04-legendas/`,
em português brasileiro, organizado por cenas e tempos, para gerar áudio em ferramenta externa.
Textos gráficos que fazem parte da composição (títulos, destaques, chips, CTA de endcard) são
preservados: não são legendas narrativas. Não preservar o áudio original nem gerar áudio no
editor. Campanhas antigas com legenda queimada e SRT continuam válidas e não são excluídas; o
caminho legado da fábrica mantém esse comportamento. Vídeos de teste não são campanhas finais
aprovadas. Regra completa e verificações: [WORKFLOW.md](WORKFLOW.md).

## CI, proteção da `main` e estado atual

- **Proteção da `main` ativa** (`PEND-GIT-01`): `required_status_checks.strict: true` com os
  checks obrigatórios `ubuntu-latest · HyperFrames 0.10.70` e
  `windows-latest · HyperFrames 0.10.70`, `enforce_admins: false`, preservação de merges
  `--no-ff` e bloqueio de `force push` e exclusão da branch.
- **Workflows auxiliares:** `temporal-pilot-ci.yml` executa como
  `ubuntu-latest · Temporal Pilot Node 22` e `windows-latest · Temporal Pilot Node 22` (sem
  colisão com `platform-validation.yml`); `studio-frontend-ci.yml` cobre o frontend Astryx e
  `tools/studio/style.css` (incluindo alvo de toque responsivo). Mapa completo de CI e padrão
  de PRs: [docs/governanca/CI-E-PRS.md](docs/governanca/CI-E-PRS.md).
- **Foco atual:** base técnica, governança R4.2 e proteção da `main` concluídas; foco na
  produção da primeira campanha comercial do Marca Salão no Video Studio local
  (`autoPublish: false`, política **VIDEO CLEAN**). Acompanhamento:
  [docs/contexto/ESTADO-ATUAL.md](docs/contexto/ESTADO-ATUAL.md) e
  [docs/contexto/PROXIMOS-PASSOS.md](docs/contexto/PROXIMOS-PASSOS.md).

## Releases e contribuição

GitHub Releases para distribuir pacotes de vídeo completos
([.github/RELEASE_TEMPLATE.md](.github/RELEASE_TEMPLATE.md)). Artes nas pastas
correspondentes, legendas em `04-legendas/`; commit e push exigem autorização própria e
alinhamento por Git entre estações ([AGENTS.md](AGENTS.md)).