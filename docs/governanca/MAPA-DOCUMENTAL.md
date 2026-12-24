# Mapa documental consolidado — AUD-01.1 (vigente)

**Base do inventário:** `main` @ `fd9d228d341e0dafa9dfc53b024253245594cdee` (22/12/2026),
com a entrega documental na branch `docs/aud-01-documentation-governance`, integrada na
`main` pela **PR #82** (merge `4c009a64`, 22/12/2026). Inventário atualizado na AUD-02.1
(+1 documento), na AUD-02.2 (+1 documento, 23/12/2026), na AUD-02.3 (+1 documento,
23/12/2026), na AUD-02.3R (+1 documento, 23/12/2026) e na AUD-02.4A
(+1 documento, 23/12/2026), na AUD-02.4B (+1 documento, 23/12/2026), na AUD-02.4B-R1 (+1 documento, 23/12/2026) e na AUD-02.4C (+3 documentos, 24/12/2026, branch experimental; n?o integrados ? main). Política de manutenção: [DOCUMENTACAO.md](DOCUMENTACAO.md). Hub oficial:
[../README.md](../README.md). Continuidade:
[../contexto/CONTINUIDADE-ENTRE-IDES.md](../contexto/CONTINUIDADE-ENTRE-IDES.md). Missões:
[GESTAO-DE-MISSOES.md](GESTAO-DE-MISSOES.md).

> **Escopo deste arquivo:** inventário vigente (seção 19 e Apêndice A) de todos os `.md`
> próprios versionados — **375 documentos**. O inventário e os adendos históricos das
> rodadas anteriores (seções 1–18 e 18-A, base 22/11/2026 até 14/12/2026) foram preservados
> sem reescrita em [MAPA-DOCUMENTAL-HISTORICO.md](MAPA-DOCUMENTAL-HISTORICO.md); não são
> inventário paralelo nem estado vigente. Nenhum arquivo foi movido ou apagado na
> AUD-01/AUD-01.1: a centralização é por índice, classificação, fontes canônicas e links;
> caminhos consumidos por código permanecem onde estão (registro na seção 4 do histórico).

## 19. Consolidação AUD-01.1 — inventário classificado (22/12/2026)

**Missões:** `MS-DOC-1001 / AUD-01` (consolidação documental) e `MS-DOC-1002 / AUD-01.1`
(revisão, correções seguras e desacoplamento do validador), somente documentais. **Base:**
`main` @ `fd9d228d341e0dafa9dfc53b024253245594cdee` (PR #80 mesclada) + documentos criados
nas duas etapas. **Escopo:** todos os `.md` próprios versionados, com classificação única;
nenhum documento foi movido ou apagado. Histórico dos mapas anteriores:
[MAPA-DOCUMENTAL-HISTORICO.md](MAPA-DOCUMENTAL-HISTORICO.md).

### 19.1 Classes oficiais

| Classe | Qtd. | Definição |
| --- | --- | --- |
| `CANONICO` | 29 | Fonte de verdade vigente do assunto; prevalece sobre resumos. |
| `COMPLEMENTAR` | 91 | Guia, template, registro editorial ou material de apoio que não contradiz a fonte canônica. |
| `HISTORICO` | 209 | Registro datado de rodada/aceite/auditoria/decisão; preservado, não é estado vigente nem autorização. |
| `DESATUALIZADO` | 2 | Descreve estado/plano superado; mantido no caminho com aviso e pendente de consolidação. |
| `DUPLICADO` | 0 | Conteúdo idêntico a outro documento (hash SHA-256 igual); não é fonte independente. |
| `CONFLITANTE` | 0 | Contradiz regra ou índice vigente; preservado sem edição, registrado como pendência. |
| `REFERENCIA_TECNICA` | 38 | Documentação técnica de módulo/runtime/contrato, consumida por código ou operação. |
| `PENDENTE_DE_REVISAO` | 8 | Não é possível decidir com segurança se está vigente, obsoleto ou conflitante sem revisão futura. |

### 19.2 Contagem por classe (375 documentos próprios)

| Classe | Documentos |
| --- | --- |
| `CANONICO` | 29 |
| `COMPLEMENTAR` | 91 |
| `HISTORICO` | 209 |
| `DESATUALIZADO` | 2 |
| `DUPLICADO` | 0 |
| `CONFLITANTE` | 0 |
| `REFERENCIA_TECNICA` | 38 |
| `PENDENTE_DE_REVISAO` | 9 |
| **Total** | **378** |

Cobertura: 360 `.md` próprios herdados de `fd9d228d` (inclui 19 devlogs versionados em
`.workspace/devlogs/`; sem eles, 341) + 3 criados na AUD-01 (`CONTINUIDADE-ENTRE-IDES.md`,
`GESTAO-DE-MISSOES.md`, `PROVA-RETOMADA-AUD-01.md`) + 4 históricos extraídos na AUD-01.1
(`ESTADO-ATUAL-HISTORICO.md`, `HANDOFF-HISTORICO.md`, `PROXIMOS-PASSOS-HISTORICO.md`,
`MAPA-DOCUMENTAL-HISTORICO.md`) + 1 da AUD-01.3/PR #83 (`R42-PROPOSTA-GOVERNANCA-PRESETS.md`)
+ 1 da AUD-02.1 (`AUD-02-1-INVENTARIO-CONTEXTO.md`) + 1 da AUD-02.2
(`AUD-02-2-MEMORIA-E-EGM.md`) + 1 da AUD-02.3 (`AUD-02-3-MCPS-SKILLS-E-AGENTES.md`) + 1 da
AUD-02.3R (`AUD-02-3R-REVISAO-E-INTEGRIDADE.md`) + 1 da AUD-02.4A
(`AUD-02-4A-PESQUISA-TECNOLOGICA.md`) + 1 da AUD-02.4B
(`AUD-02-4B-PILOTO-E-BENCHMARKS.md`) + 1 da AUD-02.4B-R1
(`AUD-02-4B-R1-CORRECAO-CI.md`) = **375**. Conferido pelo Apêndice A e por
`python tools/validate_docs.py` (que compara o inventário com os `.md` existentes).

### 19.3 Documentos problemáticos e destino (AUD-01.1)

Os 19 documentos classificados como problemáticos na AUD-01 foram revisados um a um. Nove
receberam correção segura e comprovada (templates e índices de campanha dos tenants); dois
`DESATUALIZADO` receberam aviso reforçado e permanecem preservados; oito
`PENDENTE_DE_REVISAO` receberam nota de verificação datada e seguem pendentes de decisão
editorial/comercial do titular. Nenhum original foi apagado e nenhuma decisão comercial foi
tomada pela auditoria.

| Documento | Classe AUD-01 → AUD-01.1 | Problema | Fonte canônica / evidência | Correção aplicada | Estado final |
| --- | --- | --- | --- | --- | --- |
| `docs/hyperframes-criativo/README.md` | DESATUALIZADO → DESATUALIZADO | Índice e tabela “Estado atual” são snapshot da HF-005.2 (30/11/2026), superados por HF-FIRST-06F/PR #80. | [ESTADO-ATUAL.md](../contexto/ESTADO-ATUAL.md); Git `main` @ `fd9d228d` (PR #80). | Nota AUD-01/AUD-01.1 no topo aponta o estado vigente; conteúdo preservado sem reescrita. | Aviso mantido; consolidação editorial pendente (P-09). |
| `docs/planejamento/FINALIZACAO-HYPERFRAMES-FIRST.md` | DESATUALIZADO → DESATUALIZADO | Plano de 08–09/12/2026 preso à base antiga `b8156c7b`; integração posterior mudou o estado. | [ESTADO-ATUAL.md](../contexto/ESTADO-ATUAL.md); Git `main` @ `fd9d228d`. | Nota AUD-01.1 no topo registra data, base antiga, classificação e link do estado vigente. | Aviso mantido; consolidação na investigação HyperFrames futura (P-04/P-09). |
| `templates/story_reel_vertical/CLAUDE.md` | DUPLICADO → COMPLEMENTAR | Cópia idêntica (SHA-256) do AGENTS.md da pasta e dos demais templates; mantinha política pré-VIDEO CLEAN. | MKT-VIDEO-002; [AGENTS.md](../../AGENTS.md); [WORKFLOW.md](../../WORKFLOW.md). | Convertido em ponte resumida para o `AGENTS.md` da pasta e para a decisão VIDEO CLEAN. | Resolvido (P-07); sem duplicidade. |
| `templates/youtube_horizontal/CLAUDE.md` | DUPLICADO → COMPLEMENTAR | Cópia idêntica (SHA-256) do AGENTS.md da pasta e dos demais templates; mantinha política pré-VIDEO CLEAN. | MKT-VIDEO-002; [AGENTS.md](../../AGENTS.md); [WORKFLOW.md](../../WORKFLOW.md). | Convertido em ponte resumida para o `AGENTS.md` da pasta e para a decisão VIDEO CLEAN. | Resolvido (P-07); sem duplicidade. |
| `templates/story_reel_vertical/AGENTS.md` | CONFLITANTE → COMPLEMENTAR | Linha 5 exigia vídeo legendado + SRT, contradizendo MKT-VIDEO-002; linha 109 já previa silencioso/`-an`. | MKT-VIDEO-002; [AGENTS.md](../../AGENTS.md) (Regra VIDEO CLEAN); [WORKFLOW.md](../../WORKFLOW.md). | Linha 5 alinhada ao VIDEO CLEAN (sem áudio, sem legenda narrativa queimada, sem SRT por padrão, narração TXT separada, áreas seguras) e item 4 reforçado. | Resolvido (P-07). |
| `templates/youtube_horizontal/AGENTS.md` | CONFLITANTE → COMPLEMENTAR | Linha 5 exigia vídeo legendado + SRT, contradizendo MKT-VIDEO-002; linha 109 já previa silencioso/`-an`. | MKT-VIDEO-002; [AGENTS.md](../../AGENTS.md) (Regra VIDEO CLEAN); [WORKFLOW.md](../../WORKFLOW.md). | Linha 5 alinhada ao VIDEO CLEAN (sem áudio, sem legenda narrativa queimada, sem SRT por padrão, narração TXT separada, áreas seguras) e item 4 reforçado. | Resolvido (P-07). |
| `tenants/clinica-vital/campaigns/README.md` | CONFLITANTE → COMPLEMENTAR | Índice listava 2 das 3 campanhas da pasta; faltava `camp-clinica-vital-002.json`. | JSONs de `tenants/clinica-vital/campaigns/` (3 campanhas). | Índice completado com a terceira campanha, superfícies e paciente fictícia; JSONs não alterados. | Resolvido (P-07). |
| `tenants/estudio-flow/campaigns/README.md` | CONFLITANTE → COMPLEMENTAR | Índice tinha as 2 campanhas, mas descrevia legendas `.srt` como requisito atual, em conflito com MKT-VIDEO-002. | JSONs de `tenants/estudio-flow/campaigns/`; MKT-VIDEO-002. | Nota AUD-01.1: descrição de `.srt` é da campanha legada; novas produções seguem VIDEO CLEAN. | Resolvido (P-07). |
| `tenants/marca-salao/campaigns/README.md` | CONFLITANTE → COMPLEMENTAR | README era apenas “Espaço reservado”, sem indexar as 2 campanhas existentes. | JSONs de `tenants/marca-salao/campaigns/` (2 campanhas). | Índice criado com as 2 campanhas, cenas, duração e superfícies; JSONs não alterados. | Resolvido (P-07). |
| `tenants/meu-salao/campaigns/README.md` | CONFLITANTE → COMPLEMENTAR | README era apenas “Espaço reservado”, sem indexar as 3 campanhas existentes. | JSONs de `tenants/meu-salao/campaigns/` (3 campanhas). | Índice criado com as 3 campanhas, cenas, duração e superfícies; JSONs não alterados. | Resolvido (P-07). |
| `tenants/multitrack-hub/campaigns/README.md` | CONFLITANTE → COMPLEMENTAR | Tabela listava 3 das 4 campanhas (faltava `camp-multitrack-hub-002.json`) e a seção “Renderização com áudio” parecia instrução vigente. | JSONs de `tenants/multitrack-hub/campaigns/` (4 campanhas); MKT-VIDEO-002. | Índice completado com a quarta campanha; seção de áudio marcada como pipeline legado, com VIDEO CLEAN para novas produções. | Resolvido (P-07). |
| `docs/checklist-decisoes-titular.md` | PENDENTE_DE_REVISAO → PENDENTE_DE_REVISAO | Checklist de 21/11/2026; D1–D3 seguem ABERTAS e bloqueiam publicação manual. | [GESTAO-DE-MISSOES.md](GESTAO-DE-MISSOES.md) §4 P-10; [ESTADO-ATUAL.md](../contexto/ESTADO-ATUAL.md). | Nota AUD-01.1 confirma que as decisões são do titular e permanecem abertas; conteúdo preservado. | Decisão do titular pendente (P-10); não é estado vigente. |
| `docs/hyperframes-criativo/BACKLOG.md` | PENDENTE_DE_REVISAO → PENDENTE_DE_REVISAO | Backlog datado da HF-004 com atualizações até HF-005.9; aprovações humanas (B04/B05/B06) e licenças (B20) abertas. | [ESTADO-ATUAL.md](../contexto/ESTADO-ATUAL.md); [GESTAO-DE-MISSOES.md](GESTAO-DE-MISSOES.md). | Nota AUD-01.1 no topo registra data, não vigência e pendências; conteúdo preservado. | Revisão editorial pendente (P-09). |
| `docs/planejamento/R42-CONTRATO-PRESET.md` | PENDENTE_DE_REVISAO → PENDENTE_DE_REVISAO | Registro da Fase F diz “nada foi mergeado”; código/schema/testes da fase estão presentes na `main` (`08c5806b` ancestral), mas a branch `feat/r42-presets-comerciais` não foi integrada como um todo. | Git `main` @ `fd9d228d`; `platform/src/preset-contract.ts`, `validate-preset.ts`; branch remota r42; decisão comercial P-10. | Nota AUD-01.1 com a verificação no Git e a distinção entre artefatos da fase na main e integração da branch; conteúdo preservado. | Aderência funcional e decisão comercial pendentes (P-09/P-10). |
| `docs/planejamento/R42-DRIVER.md` | PENDENTE_DE_REVISAO → PENDENTE_DE_REVISAO | Contrato do driver R4.2 está versionado na `main`; a execução histórica não foi reexecutada e a branch r42 não foi integrada como um todo. | Git `main` @ `fd9d228d`; `docs/planejamento/R42-DRIVER.md`. | Nota AUD-01.1 registra o que está na main, o que não foi reexecutado e a pendência; conteúdo preservado. | Aderência funcional e decisão comercial pendentes (P-09/P-10). |
| `docs/planejamento/R42-FASE-I.md` | PENDENTE_DE_REVISAO → PENDENTE_DE_REVISAO | Fase I diz “nada foi mesclado na main”; `preset-integrity.ts` e registro de templates estão na `main` (`dd8197d7` ancestral), mas a branch r42 não foi integrada como um todo. | Git `main` @ `fd9d228d`; `platform/src/preset-integrity.ts`; branch r42; P-10. | Nota AUD-01.1 diferencia os artefatos presentes na main da integração da branch; conteúdo preservado. | Aderência funcional e decisão comercial pendentes (P-09/P-10). |
| `docs/planejamento/R42-FASE-J.md` | PENDENTE_DE_REVISAO → PENDENTE_DE_REVISAO | Fase J diz “sem PR e sem merge”; `preset-catalog.ts` está na `main` (`30ae7f1f`/`dd8197d7` ancestrais), mas a branch r42 não foi integrada como um todo. | Git `main` @ `fd9d228d`; `platform/src/preset-catalog.ts`; branch r42; P-10. | Nota AUD-01.1 diferencia os artefatos presentes na main da integração da branch; conteúdo preservado. | Aderência funcional e decisão comercial pendentes (P-09/P-10). |
| `docs/planejamento/R42-FASE-N.md` | PENDENTE_DE_REVISAO → PENDENTE_DE_REVISAO | Fase N diz “sem PR, sem merge”; artefatos N.1–N.3 estão na `main` (`af8fd7ce`/`e891f7be` ancestrais), N.4/N.5 não reverificados; branch r42 não integrada como um todo. | Git `main` @ `fd9d228d`; `tools/ci_studio_preset_reuse_proof.py`; branch r42; P-10. | Nota AUD-01.1 registra o verificado, o não reverificado e a pendência; conteúdo preservado. | Aderência funcional e decisão comercial pendentes (P-09/P-10). |
| `docs/planejamento/TEMPORAL-02-validacao-de-composition.md` | PENDENTE_DE_REVISAO → PENDENTE_DE_REVISAO | PRD em revisão; fatias já integradas não aprovam o PRD completo. | [ESTADO-ATUAL.md](../contexto/ESTADO-ATUAL.md); [GESTAO-DE-MISSOES.md](GESTAO-DE-MISSOES.md). | Nota AUD-01.1 no topo registra que o PRD segue em revisão e não autoriza nova fatia; conteúdo preservado. | Revisão pendente (P-09/P-10). |

### 19.4 Decisões de consolidação

- **Centralização por índice e classificação, sem movimentação física.** `docs/README.md`
  é o hub oficial; fontes canônicas continuam nos caminhos atuais. Consumidores de código e
  filtros de CI preservam os caminhos registrados na seção 4 do mapa histórico. Caminhos
  antigos → novos: **nenhum**.
- **Histórico separado sem reescrita (AUD-01.1).** As zonas históricas de `ESTADO-ATUAL.md`,
  `HANDOFF.md`, `PROXIMOS-PASSOS.md` e das seções 1–18/18-A de `MAPA-DOCUMENTAL.md` foram
  extraídas para arquivos `*-HISTORICO.md` no mesmo diretório (links relativos preservados).
  Os arquivos vivos contêm somente o estado vigente; não dependem mais de um marcador
  específico de missão (o validador aceita, opcionalmente, marcador genérico
  `FIM-DO-ESTADO-VIGENTE` e classes históricas no Apêndice A).
- **Correções seguras e pendências preservadas.** Os 4 arquivos de
  `templates/{story_reel_vertical,youtube_horizontal}/{AGENTS,CLAUDE}.md` foram alinhados ao
  VIDEO CLEAN (MKT-VIDEO-002), com `CLAUDE.md` convertido em ponte para o `AGENTS.md` da
  pasta; os 5 `tenants/*/campaigns/README.md` foram completados conforme os JSONs existentes,
  sem editar JSONs, presets, tenants ou campanhas (P-07 resolvida; classes `DUPLICADO` e
  `CONFLITANTE` em zero documentos). Propostas comerciais, aprovações humanas, licenças,
  decisões D1–D3 e aderência integral dos R42/TEMPORAL-02 permanecem registradas como
  pendências (P-09/P-10), sem decisão automática.
- **Validador local desacoplado (AUD-01.1).** `tools/validate_docs.py` deixou de depender de
  números de PR, SHAs, datas, IDs de missão ou contagens fixas: usa a tabela de missões de
  `GESTAO-DE-MISSOES.md`, a listagem real de arquivos versionados (`git ls-files`, com
  fallback de varredura em raízes sintéticas), o inventário do mapa e os testes sintéticos em
  `tools/tests/test_validate_docs.py`. Continua somente leitura, sem serviços externos e sem
  workflow de CI (decisão futura do titular).
- **Ausência de relatório próprio da HF-FIRST-06F:** não há arquivo dedicado em
  `docs/hyperframes-criativo/`; o estado daquela frente está em `ESTADO-ATUAL.md` e no
  histórico da PR #80. Registrado como pendência P-08, sem inventar relatório.

### 19.5 Terceiros, gerados e locais (fora do inventário de `.md` próprios)

| Conjunto | Tratamento |
| --- | --- |
| `.agents/skills/**`, `.agents/plugins/egm/**`, `.agents/plugins/marketplace.json` | **Terceiros** (bundle EGM/upstream); não reorganizar, não contar como documentação própria. `AGENTS.md`/`CLAUDE.md` só referenciam. |
| `node_modules/`, `platform/dist/`, `tools/studio/frontend/dist/`, caches `.hyperframes/` | Gerados/dependências não versionados; fora do inventário. |
| `.workspace/logs/`, `.workspace/tmp/`, `.workspace/archives/`, `.workspace/worktrees/`, `.workspace/creative-lab/`, `.workspace/tools/`, `.workspace/clones/` | **Locais por estação**, ignorados pelo Git (exceto os 19 devlogs versionados de propósito em `.workspace/devlogs/`). Não sincronizam; o inventário registra os caminhos citados nos documentos e evidências, sem copiar segredos. |
| `.workspace/archives/aud-01/20261222-0902/` | Backup local da AUD-01 (47 itens, `manifesto.json`, `SHA256SUMS.txt`, `verificacao.json`); originais não alterados. |
| `.abacusai/` | Configuração local privada da estação (não versionada); excluída do backup e não inventariada; nenhum segredo copiado. |
| Arquivos gerados de campanha/portal/calendário | Preservados nos caminhos; só mudam pelo gerador (`tools/publish_pack.py`, `tools/review_dashboard.py`, `tools/campaign_calendar.py`). |

## Apêndice A — Inventário classificado completo (AUD-01.1)

Todos os `.md` próprios versionados considerados na base `fd9d228d` mais os documentos
criados na AUD-01, os históricos extraídos na AUD-01.1, a proposta da AUD-01.3/PR #83 e os
relatórios da AUD-02.1, da AUD-02.2, da AUD-02.3, da AUD-02.3R, da AUD-02.4A, da AUD-02.4B e da AUD-02.4B-R1 (**375 linhas**, uma por documento).
A coluna **Classe** usa exclusivamente as oito classes da seção 19.1; a coluna
**Observação** registra dependência de caminho, geração, conflito, correção ou pendência
quando aplicável.

| Caminho | Classe | Observação |
| --- | --- | --- |
| `.github/PULL_REQUEST_TEMPLATE.md` | COMPLEMENTAR | Template do GitHub; preservado no caminho exigido pela plataforma. |
| `.github/RELEASE_TEMPLATE.md` | COMPLEMENTAR | Template do GitHub; preservado no caminho exigido pela plataforma. |
| `.workspace/devlogs/etapa5-agente1.md` | HISTORICO | Devlog versionado de propósito (consolidação via tools/devlog_sync.py); exceção documentada. |
| `.workspace/devlogs/etapa5-agente1b.md` | HISTORICO | Devlog versionado de propósito (consolidação via tools/devlog_sync.py); exceção documentada. |
| `.workspace/devlogs/etapa5-agente2.md` | HISTORICO | Devlog versionado de propósito (consolidação via tools/devlog_sync.py); exceção documentada. |
| `.workspace/devlogs/etapa5-agente2b.md` | HISTORICO | Devlog versionado de propósito (consolidação via tools/devlog_sync.py); exceção documentada. |
| `.workspace/devlogs/etapa5-agente3.md` | HISTORICO | Devlog versionado de propósito (consolidação via tools/devlog_sync.py); exceção documentada. |
| `.workspace/devlogs/etapa5-agente4.md` | HISTORICO | Devlog versionado de propósito (consolidação via tools/devlog_sync.py); exceção documentada. |
| `.workspace/devlogs/etapa5-agente5.md` | HISTORICO | Devlog versionado de propósito (consolidação via tools/devlog_sync.py); exceção documentada. |
| `.workspace/devlogs/etapa5-agente6.md` | HISTORICO | Devlog versionado de propósito (consolidação via tools/devlog_sync.py); exceção documentada. |
| `.workspace/devlogs/etapa5-agente7.md` | HISTORICO | Devlog versionado de propósito (consolidação via tools/devlog_sync.py); exceção documentada. |
| `.workspace/devlogs/etapa5-agente8.md` | HISTORICO | Devlog versionado de propósito (consolidação via tools/devlog_sync.py); exceção documentada. |
| `.workspace/devlogs/etapa5-agente9.md` | HISTORICO | Devlog versionado de propósito (consolidação via tools/devlog_sync.py); exceção documentada. |
| `.workspace/devlogs/etapa6-agente1.md` | HISTORICO | Devlog versionado de propósito (consolidação via tools/devlog_sync.py); exceção documentada. |
| `.workspace/devlogs/etapa6-agente2.md` | HISTORICO | Devlog versionado de propósito (consolidação via tools/devlog_sync.py); exceção documentada. |
| `.workspace/devlogs/etapa6-agente3.md` | HISTORICO | Devlog versionado de propósito (consolidação via tools/devlog_sync.py); exceção documentada. |
| `.workspace/devlogs/etapa6-agente4.md` | HISTORICO | Devlog versionado de propósito (consolidação via tools/devlog_sync.py); exceção documentada. |
| `.workspace/devlogs/etapa6-agente5.md` | HISTORICO | Devlog versionado de propósito (consolidação via tools/devlog_sync.py); exceção documentada. |
| `.workspace/devlogs/etapa6-agente6.md` | HISTORICO | Devlog versionado de propósito (consolidação via tools/devlog_sync.py); exceção documentada. |
| `.workspace/devlogs/etapa6-agente7.md` | HISTORICO | Devlog versionado de propósito (consolidação via tools/devlog_sync.py); exceção documentada. |
| `.workspace/devlogs/etapa6-agente8.md` | HISTORICO | Devlog versionado de propósito (consolidação via tools/devlog_sync.py); exceção documentada. |
| `00-briefings/README.md` | COMPLEMENTAR | Guia/template de briefing de campanha. |
| `00-briefings/TEMPLATE-BRIEFING.md` | COMPLEMENTAR | Guia/template de briefing de campanha. |
| `00-briefings/campanhas/NS-001/ADAPTACAO-CANAIS-E-UTM.md` | HISTORICO | Briefing e registros editoriais datados de campanha; preservados no caminho. |
| `00-briefings/campanhas/NS-001/AUDITORIA-EDITORIAL-2026-11-24.md` | HISTORICO | Briefing e registros editoriais datados de campanha; preservados no caminho. |
| `00-briefings/campanhas/NS-001/AUDITORIA-IDENTIDADE-VISUAL.md` | HISTORICO | Briefing e registros editoriais datados de campanha; preservados no caminho. |
| `00-briefings/campanhas/NS-001/INVENTARIO-CAPTURAS-E-PLANO-GRAVACAO.md` | HISTORICO | Briefing e registros editoriais datados de campanha; preservados no caminho. |
| `00-briefings/campanhas/NS-001/MATRIZ-VERACIDADE-COMERCIAL.md` | HISTORICO | Briefing e registros editoriais datados de campanha; preservados no caminho. |
| `00-briefings/campanhas/NS-001/NS-001-PACOTE-DE-APROVACAO-EDITORIAL.md` | HISTORICO | Briefing e registros editoriais datados de campanha; preservados no caminho. |
| `00-briefings/campanhas/NS-001/PLANO-CONTINUIDADE-PRODUCAO.md` | HISTORICO | Briefing e registros editoriais datados de campanha; preservados no caminho. |
| `00-briefings/campanhas/NS-001/PLANO-PRODUCAO-VIDEO-STUDIO.md` | HISTORICO | Briefing e registros editoriais datados de campanha; preservados no caminho. |
| `00-briefings/campanhas/NS-001/REGISTRO-APROVACAO-2026-11-24.md` | HISTORICO | Briefing e registros editoriais datados de campanha; preservados no caminho. |
| `00-briefings/campanhas/NS-001/VALIDACAO-EXECUCAO-2026-11-05.md` | HISTORICO | Briefing e registros editoriais datados de campanha; preservados no caminho. |
| `00-briefings/campanhas/NS-001/VALIDACAO-FUNCIONAL-AGENDA.md` | HISTORICO | Briefing e registros editoriais datados de campanha; preservados no caminho. |
| `00-briefings/campanhas/NS-001/briefing.md` | HISTORICO | Briefing e registros editoriais datados de campanha; preservados no caminho. |
| `00-briefings/campanhas/NS-002/NS-002-H02-variacao-carga-cognitiva.md` | HISTORICO | Briefing e registros editoriais datados de campanha; preservados no caminho. |
| `00-briefings/campanhas/NS-002/briefing.md` | HISTORICO | Briefing e registros editoriais datados de campanha; preservados no caminho. |
| `01-insta-stories/EDITAR_CAPCUT.md` | COMPLEMENTAR | Guia de pasta/formato editorial. |
| `01-insta-stories/README.md` | COMPLEMENTAR | Guia de pasta/formato editorial. |
| `02-hooks/README.md` | COMPLEMENTAR | Guia de pasta/formato editorial. |
| `02-hooks/campanhas/NS-001/RECOMENDACAO-HOOK-2026-11-24.md` | HISTORICO | Hooks/roteiro/storyboard datados de campanha; histórico editorial. |
| `02-hooks/campanhas/NS-001/hooks.md` | HISTORICO | Hooks/roteiro/storyboard datados de campanha; histórico editorial. |
| `02-hooks/campanhas/NS-002/hooks.md` | HISTORICO | Hooks/roteiro/storyboard datados de campanha; histórico editorial. |
| `02-reels-shorts/README.md` | COMPLEMENTAR | Guia de pasta/formato editorial. |
| `02-reels-shorts/demo_link_agendamento/README.md` | HISTORICO | Registro/prova editorial datada de campanha ou piloto; não é campanha aprovada automaticamente. |
| `02-reels-shorts/hf-piloto-001-organizacao-agenda/README.md` | HISTORICO | Registro/prova editorial datada de campanha ou piloto; não é campanha aprovada automaticamente. |
| `02-reels-shorts/hf-piloto-001-organizacao-agenda/direcao-de-cenas.md` | HISTORICO | Registro/prova editorial datada de campanha ou piloto; não é campanha aprovada automaticamente. |
| `02-reels-shorts/ns-001-reels-organizacao-agenda/APROVEITAMENTO-NS-002.md` | HISTORICO | Registro/prova editorial datada de campanha ou piloto; não é campanha aprovada automaticamente. |
| `02-reels-shorts/ns-001-reels-organizacao-agenda/PILOTO-NS-001-REELS.md` | HISTORICO | Registro/prova editorial datada de campanha ou piloto; não é campanha aprovada automaticamente. |
| `02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v1/INDICE-ENTREGA.md` | HISTORICO | Registro/prova editorial datada de campanha ou piloto; não é campanha aprovada automaticamente. |
| `02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v2/INDICE-ENTREGA.md` | HISTORICO | Registro/prova editorial datada de campanha ou piloto; não é campanha aprovada automaticamente. |
| `02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v21/README-v21.md` | HISTORICO | Registro/prova editorial datada de campanha ou piloto; não é campanha aprovada automaticamente. |
| `02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v22/README-v22.md` | HISTORICO | Registro/prova editorial datada de campanha ou piloto; não é campanha aprovada automaticamente. |
| `02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v23/README-v23.md` | HISTORICO | Registro/prova editorial datada de campanha ou piloto; não é campanha aprovada automaticamente. |
| `02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v24/README-v24.md` | HISTORICO | Registro/prova editorial datada de campanha ou piloto; não é campanha aprovada automaticamente. |
| `02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v25/README-v25.md` | HISTORICO | Registro/prova editorial datada de campanha ou piloto; não é campanha aprovada automaticamente. |
| `02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v26/RELATORIO-FINAL.md` | HISTORICO | Registro/prova editorial datada de campanha ou piloto; não é campanha aprovada automaticamente. |
| `02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v27/GUIA-REUTILIZACAO.md` | HISTORICO | Registro/prova editorial datada de campanha ou piloto; não é campanha aprovada automaticamente. |
| `02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v27/RELATORIO-FINAL.md` | HISTORICO | Registro/prova editorial datada de campanha ou piloto; não é campanha aprovada automaticamente. |
| `02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v28/RELATORIO-FINAL.md` | HISTORICO | Registro/prova editorial datada de campanha ou piloto; não é campanha aprovada automaticamente. |
| `02-reels-shorts/ns-001-reels-organizacao-agenda/legenda-rascunho.md` | HISTORICO | Registro/prova editorial datada de campanha ou piloto; não é campanha aprovada automaticamente. |
| `02-reels-shorts/ns-001-reels-organizacao-agenda/prova-local/PROVA-LOCAL.md` | HISTORICO | Registro/prova editorial datada de campanha ou piloto; não é campanha aprovada automaticamente. |
| `02-reels-shorts/ns-001-reels-organizacao-agenda/resultado-03/RELATORIO.md` | HISTORICO | Registro/prova editorial datada de campanha ou piloto; não é campanha aprovada automaticamente. |
| `02-reels-shorts/ns-001-reels-organizacao-agenda/resultado-03/handoff-publicacao-manual.md` | HISTORICO | Registro/prova editorial datada de campanha ou piloto; não é campanha aprovada automaticamente. |
| `02-reels-shorts/ns002-piloto-01/README.md` | HISTORICO | Registro/prova editorial datada de campanha ou piloto; não é campanha aprovada automaticamente. |
| `02-reels-shorts/r002-agenda-ficticia/README.md` | HISTORICO | Registro/prova editorial datada de campanha ou piloto; não é campanha aprovada automaticamente. |
| `03-roteiros/README.md` | COMPLEMENTAR | Guia de pasta/formato editorial. |
| `03-roteiros/campanhas/NS-001/roteiro-001.md` | HISTORICO | Hooks/roteiro/storyboard datados de campanha; histórico editorial. |
| `03-roteiros/campanhas/NS-001/storyboard-001.md` | HISTORICO | Hooks/roteiro/storyboard datados de campanha; histórico editorial. |
| `03-roteiros/campanhas/NS-002/roteiro-001.md` | HISTORICO | Hooks/roteiro/storyboard datados de campanha; histórico editorial. |
| `03-roteiros/campanhas/NS-002/stories-001.md` | HISTORICO | Hooks/roteiro/storyboard datados de campanha; histórico editorial. |
| `03-youtube-pdf/README.md` | COMPLEMENTAR | Guia de pasta/formato editorial. |
| `04-legendas/README.md` | COMPLEMENTAR | Guia de pasta/formato editorial. |
| `04-legendas/calendario-editorial.md` | COMPLEMENTAR | Gerado por tools/campaign_calendar.py; não editar à mão. |
| `04-legendas/instagram_captions.md` | COMPLEMENTAR | Legenda/roteiro editorial complementar; preservar referência publicada. |
| `04-legendas/legendas_cards.md` | COMPLEMENTAR | Legenda/roteiro editorial complementar; preservar referência publicada. |
| `04-legendas/pacotes-publicacao/clinica-vital/camp-clinica-vital-002/facebook-reels.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/clinica-vital/camp-clinica-vital-002/instagram-reels.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/clinica-vital/camp-clinica-vital-002/youtube-shorts.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/clinica-vital/camp-saas-demo-clinica-vital-001/facebook-reels.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/clinica-vital/camp-saas-demo-clinica-vital-001/instagram-reels.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/clinica-vital/camp-saas-demo-clinica-vital-001/youtube-shorts.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/clinica-vital/camp-saas-demo-clinica-vital-002/facebook-reels.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/clinica-vital/camp-saas-demo-clinica-vital-002/instagram-reels.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/clinica-vital/camp-saas-demo-clinica-vital-002/youtube-shorts.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/estudio-flow/camp-saas-demo-estudio-flow-001/facebook-reels.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/estudio-flow/camp-saas-demo-estudio-flow-001/instagram-reels.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/estudio-flow/camp-saas-demo-estudio-flow-001/youtube-shorts.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/estudio-flow/camp-saas-demo-estudio-flow-002/facebook-reels.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/estudio-flow/camp-saas-demo-estudio-flow-002/instagram-reels.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/estudio-flow/camp-saas-demo-estudio-flow-002/youtube-shorts.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/marca-salao/camp-saas-demo-marca-salao-001/facebook-reels.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/marca-salao/camp-saas-demo-marca-salao-001/instagram-reels.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/marca-salao/camp-saas-demo-marca-salao-001/youtube-shorts.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/marca-salao/camp-saas-demo-ns001-agenda-001/facebook-reels.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/marca-salao/camp-saas-demo-ns001-agenda-001/instagram-reels.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/marca-salao/camp-saas-demo-ns001-agenda-001/youtube-shorts.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/meu-salao/camp-meu-salao-002/facebook-reels.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/meu-salao/camp-meu-salao-002/instagram-reels.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/meu-salao/camp-meu-salao-002/youtube-shorts.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/meu-salao/camp-saas-demo-meu-salao-001/facebook-reels.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/meu-salao/camp-saas-demo-meu-salao-001/instagram-reels.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/meu-salao/camp-saas-demo-meu-salao-001/youtube-shorts.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/meu-salao/camp-saas-demo-meu-salao-002/facebook-reels.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/meu-salao/camp-saas-demo-meu-salao-002/instagram-reels.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/meu-salao/camp-saas-demo-meu-salao-002/youtube-shorts.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/multitrack-hub/camp-multitrack-hub-002/facebook-reels.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/multitrack-hub/camp-multitrack-hub-002/instagram-reels.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/multitrack-hub/camp-multitrack-hub-002/youtube-shorts.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/multitrack-hub/camp-shorts-completo-multitrack-001/facebook-reels.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/multitrack-hub/camp-shorts-completo-multitrack-001/instagram-reels.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/multitrack-hub/camp-shorts-completo-multitrack-001/youtube-shorts.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/multitrack-hub/camp-shorts-rateios-002/facebook-reels.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/multitrack-hub/camp-shorts-rateios-002/instagram-reels.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/multitrack-hub/camp-shorts-rateios-002/youtube-shorts.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/multitrack-hub/camp-shorts-stems-workflow-003/facebook-reels.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/multitrack-hub/camp-shorts-stems-workflow-003/instagram-reels.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/multitrack-hub/camp-shorts-stems-workflow-003/youtube-shorts.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/roteiro_0802_cadastro_profissional.md` | COMPLEMENTAR | Legenda/roteiro editorial complementar; preservar referência publicada. |
| `04-legendas/roteiro_demo_link_agendamento.md` | COMPLEMENTAR | Legenda/roteiro editorial complementar; preservar referência publicada. |
| `04-legendas/roteiro_enviar_link.md` | COMPLEMENTAR | Legenda/roteiro editorial complementar; preservar referência publicada. |
| `05-mensuracao/GUIA-MENSURACAO-NS001-NS002.md` | COMPLEMENTAR | Guia de mensuração/validação de destinos (ensaios fictícios declarados). |
| `05-review-portal/README.md` | REFERENCIA_TECNICA | Gerado por tools/review_dashboard.py; não editar à mão; consumido por gates. |
| `06-validacao-destinos/GUIA-VALIDACAO-DESTINOS-NS001-NS002.md` | COMPLEMENTAR | Guia de mensuração/validação de destinos (ensaios fictícios declarados). |
| `AGENTS.md` | CANONICO | Contrato operacional; diretiva EGM e regras preservadas; verificado por tools/verify_egm_install.py (não mover). |
| `CLAUDE.md` | CANONICO | Entrada resumida de IDE; aponta para AGENTS.md; verificado por tools/verify_egm_install.py (não mover). |
| `README.md` | CANONICO | Apresentação curta do repositório; aponta para docs/README.md. |
| `WORKFLOW.md` | CANONICO | Fluxo de marketing e política VIDEO CLEAN (MKT-VIDEO-002). |
| `contexto_projeto.md` | HISTORICO | Devlog acumulativo; alvo padrão de tools/devlog_sync.py (não mover). |
| `contexto_projeto_6.md` | HISTORICO | Snapshot v6 pós-Etapa 13.1; números da base `642f570`. |
| `docs/ARQUIVAMENTO-DE-CAMPANHAS.md` | COMPLEMENTAR | Procedimento de arquivamento de campanhas. |
| `docs/INICIO-AQUI.md` | COMPLEMENTAR | Porta de entrada curta reconciliada na AUD-02.4B-R1; aponta protocolo de continuidade, missões e contagem vigente (378 documentos). |
| `docs/README.md` | CANONICO | Hub oficial da documentação; links para AUD-02.1 a AUD-02.4B-R1 e contagem vigente do mapa (375 documentos), reconciliado na AUD-02.4B-R1. |
| `docs/analytics-utm-playbook.md` | CANONICO | Playbook de analytics/UTM; consumidor de código depende do caminho (não mover). |
| `docs/arquitetura-fabrica.md` | CANONICO | Arquitetura da fábrica; contagens na base indicada e trechos históricos sinalizados. |
| `docs/auditorias/AUDITORIA-ARQUITETURA-E-DUPLICACOES-N001-2026-12-01.md` | HISTORICO | Auditoria/relatório datado; referência histórica, não prova automática do estado. |
| `docs/auditorias/AUDITORIA-CI-E-GOVERNANCA-N003-2026-12-02.md` | HISTORICO | Auditoria/relatório datado; referência histórica, não prova automática do estado. |
| `docs/auditorias/AUDITORIA-CONTRATOS-E-SCHEMAS-N003-2026-12-02.md` | HISTORICO | Auditoria/relatório datado; referência histórica, não prova automática do estado. |
| `docs/auditorias/AUDITORIA-PIPELINE-HYPERFRAMES-E-ONBOARDING-N003-2026-12-02.md` | HISTORICO | Auditoria/relatório datado; referência histórica, não prova automática do estado. |
| `docs/auditorias/AUDITORIA-PROJETO-2026-11-22.md` | HISTORICO | Auditoria/relatório datado; referência histórica, não prova automática do estado. |
| `docs/auditorias/AUDITORIA-QA-AUDIOVISUAL-E-RESILIENCIA-N003-2026-12-02.md` | HISTORICO | Auditoria/relatório datado; referência histórica, não prova automática do estado. |
| `docs/auditorias/AUDITORIA-RESPONSIVIDADE-E-ACESSIBILIDADE-STUDIO-N003-2026-12-02.md` | HISTORICO | Auditoria/relatório datado; referência histórica, não prova automática do estado. |
| `docs/auditorias/CONSOLIDACAO-DOCUMENTAL-2026-11-22.md` | HISTORICO | Auditoria/relatório datado; referência histórica, não prova automática do estado. |
| `docs/auditorias/INVENTARIO-TERCEIROS-E-LICENCAS-N001-2026-12-01.md` | HISTORICO | Auditoria/relatório datado; referência histórica, não prova automática do estado. |
| `docs/auditorias/JOB-PRESO-EM-RUNNING-I005-2026-12-02.md` | HISTORICO | Auditoria/relatório datado; referência histórica, não prova automática do estado. |
| `docs/auditorias/MIDIAS-ORFAS-E-GATES-N001-2026-12-01.md` | HISTORICO | Auditoria/relatório datado; referência histórica, não prova automática do estado. |
| `docs/auditorias/NS-001-PRONTIDAO-COMERCIAL.md` | HISTORICO | Auditoria/relatório datado; referência histórica, não prova automática do estado. |
| `docs/auditorias/PARECER-INTEGRACAO-PR-40-N003-2026-12-02.md` | HISTORICO | Auditoria/relatório datado; referência histórica, não prova automática do estado. |
| `docs/auditorias/PIPELINE-OPERACIONAL-E-ALTERNATIVAS-NS-001-N001-2026-12-01.md` | HISTORICO | Auditoria/relatório datado; referência histórica, não prova automática do estado. |
| `docs/auditorias/RELATORIO-FINAL-I-015-I-016-HOMOLOGACAO.md` | HISTORICO | Auditoria/relatório datado; referência histórica, não prova automática do estado. |
| `docs/auditorias/RELATORIO-FINAL-N003-2026-12-02.md` | HISTORICO | Auditoria/relatório datado; referência histórica, não prova automática do estado. |
| `docs/auditorias/RELATORIO-I-006-CONSOLIDACAO-2026-12-02.md` | HISTORICO | Auditoria/relatório datado; referência histórica, não prova automática do estado. |
| `docs/checklist-decisoes-titular.md` | PENDENTE_DE_REVISAO | Checklist datado (21/11/2026); nota AUD-01.1 confirma D1–D3 ABERTAS; decisão do titular pendente (P-10). |
| `docs/contexto/CONTINUIDADE-ENTRE-IDES.md` | CANONICO | Protocolo obrigatório de retomada entre IDEs e estações (12 passos, precedência, execução, encerramento e troca de IDE); atualizado na AUD-01.1. |
| `docs/contexto/CONTINUIDADE-HF004-OUTRA-IDE.md` | HISTORICO | Handoff datado da HF-004 (28/11/2026); banner AUD-01; não é protocolo vigente. |
| `docs/contexto/ESTADO-ATUAL-HISTORICO.md` | HISTORICO | Histórico extraído sem reescrita de ESTADO-ATUAL.md na AUD-01.1 (22/12/2026); preserva 3.166 linhas das rodadas anteriores. Não é estado vigente. |
| `docs/contexto/ESTADO-ATUAL.md` | CANONICO | Zona vigente única da AUD-01.1; histórico preservado sem reescrita em ESTADO-ATUAL-HISTORICO.md. |
| `docs/contexto/HANDOFF-HISTORICO.md` | HISTORICO | Histórico extraído sem reescrita de HANDOFF.md na AUD-01.1 (22/12/2026); preserva 1.178 linhas de handoffs anteriores. Não é instrução de retomada. |
| `docs/contexto/HANDOFF.md` | CANONICO | Zona vigente única da AUD-01.1; histórico preservado sem reescrita em HANDOFF-HISTORICO.md. |
| `docs/contexto/PROMPT-RETOMADA-HF004.md` | HISTORICO | Prompt datado da HF-004; banner AUD-01; não é instrução de retomada. |
| `docs/contexto/PROVA-RETOMADA-AUD-01.md` | COMPLEMENTAR | Prova documental simulada em 22/12/2026 (12 perguntas e cenários A/B/C); não executada em outra IDE real. |
| `docs/contexto/PROXIMOS-PASSOS-HISTORICO.md` | HISTORICO | Histórico extraído sem reescrita de PROXIMOS-PASSOS.md na AUD-01.1 (22/12/2026); preserva 1.329 linhas de filas anteriores. Não é fila vigente. |
| `docs/contexto/PROXIMOS-PASSOS.md` | CANONICO | Zona vigente única da AUD-01.1; histórico preservado sem reescrita em PROXIMOS-PASSOS-HISTORICO.md. |
| `docs/contexto/README.md` | CANONICO | Índice de contexto; estado vigente e histórico separados, com referência às missões AUD-02.1 a AUD-02.4B-R1 e à contagem de 375 documentos (reconciliado na AUD-02.4B-R1). |
| `docs/decisoes/MKT-BRAND-001-marca-salao-meu-salao-studio-bella.md` | CANONICO | Decisão vigente de marca, vídeo, plataforma ou direção do Studio. |
| `docs/decisoes/MKT-PIPELINE-001-pipeline-criativo-modular.md` | HISTORICO | Decisão histórica; nota datada aponta para a fonte vigente (MKT-VIDEO-002/003 ou platform/README). |
| `docs/decisoes/MKT-PLATFORM-001-plataforma-multiprojeto.md` | HISTORICO | Decisão histórica; nota datada aponta para a fonte vigente (MKT-VIDEO-002/003 ou platform/README). |
| `docs/decisoes/MKT-VIDEO-001-producao-modular.md` | HISTORICO | Decisão histórica; nota datada aponta para a fonte vigente (MKT-VIDEO-002/003 ou platform/README). |
| `docs/decisoes/MKT-VIDEO-002-video-clean-narracao-separada.md` | CANONICO | Decisão vigente de marca, vídeo, plataforma ou direção do Studio. |
| `docs/decisoes/MKT-VIDEO-003-hyperframes-motor-principal.md` | CANONICO | Decisão vigente de marca, vídeo, plataforma ou direção do Studio. |
| `docs/decisoes/MKT-VIDEO-004-hyperframes-first-video-studio.md` | CANONICO | Decisão vigente de marca, vídeo, plataforma ou direção do Studio. |
| `docs/designs/GUIA-EGM.md` | CANONICO | Guia multi-harness do EGM; verificado por tools/verify_egm_install.py (não mover). |
| `docs/designs/README.md` | CANONICO | Especificações aprovadas EGM; verificado por tools/verify_egm_install.py (não mover). |
| `docs/designs/RODADA-NOTURNA-FLUXO-CAMPANHA-STUDIO.md` | CANONICO | Especificação aprovada do fluxo integrado de provas/Studio/ZIP/backup. |
| `docs/designs/SITEMAP.md` | CANONICO | Índice de designs aprovados; verificado por tools/verify_egm_install.py (não mover). |
| `docs/engenharia-contexto/AUD-02-1-INVENTARIO-CONTEXTO.md` | HISTORICO | Relatório datado da AUD-02.1 (MS-CONTEXT-2001): inventário dos mecanismos de contexto, memória, skills, MCP, EGM e IDEs da estação; aprofundamento concluído na AUD-02.2. |
| `docs/engenharia-contexto/AUD-02-2-MEMORIA-E-EGM.md` | HISTORICO | Relatório datado da AUD-02.2 (MS-MEMORY-2002): auditoria de memória, AI Memory/PR #1, `.ai-memory.toml`, EGM, cenários A–E, riscos e decisões do titular. |
| `docs/engenharia-contexto/AUD-02-3-MCPS-SKILLS-E-AGENTES.md` | HISTORICO | Relatório datado da AUD-02.3 (MS-TOOLS-2003): MCPs, skills, agentes, plugins, integrações, custo de contexto e compatibilidade entre IDEs; achados `CTX-TOOLS-001+`, cenários C01–C10, simulações P01–P10 e decisões D12–D19. |
| `docs/engenharia-contexto/AUD-02-3R-REVISAO-E-INTEGRIDADE.md` | HISTORICO | Relatório datado da AUD-02.3R (MS-TOOLS-REVIEW-2004): revisão independente dos achados, integridade do `skills-lock.json` conferida (9/9), espelhos das skills, correção de métricas, diagnóstico do EGM/Antigravity, do MCP do Studio e da integração GitHub; provas R01–R12 e decisões D20–D26. |
| `docs/engenharia-contexto/AUD-02-4A-PESQUISA-TECNOLOGICA.md` | HISTORICO | Relatório datado da AUD-02.4A (MS-RESEARCH-2005): pesquisa comparativa de memória, indexação de código, engenharia de contexto, MCPs, skills, orquestração, IDEs, documentação, busca local e modelos locais; comparação ponderada, cenários A–F, finalistas e decisões D27–D34. |
| `docs/governanca/CI-E-PRS.md` | CANONICO | Mapa de CI, gates locais e PRs; nota AUD-01/AUD-01.1 sobre o validador local e testes sintéticos; o validador não executa CI. |
| `docs/governanca/DOCUMENTACAO.md` | CANONICO | Política de manutenção documental; §6 descreve o validador local somente leitura desacoplado de PR/SHA/missão fixos (AUD-01.1). |
| `docs/governanca/GESTAO-DE-MISSOES.md` | CANONICO | Estados de missão, critérios e pendências P-01 a P-10; atualizado na AUD-02.4B-R1 com o ciclo AUD-02.1 a AUD-02.4B-R1 concluído e a AUD-02.4C apenas proposta. |
| `docs/governanca/MAPA-DOCUMENTAL-HISTORICO.md` | HISTORICO | Seções 1–18 e 18-A do mapa (inventário de 22/11/2026 e adendos até 14/12/2026) extraídas sem reescrita na AUD-01.1; mapa vigente em MAPA-DOCUMENTAL.md. |
| `docs/governanca/MAPA-DOCUMENTAL.md` | CANONICO | Este inventário classificado vigente (seção 19 e Apêndice A); seções 1–18 e 18-A preservadas em MAPA-DOCUMENTAL-HISTORICO.md. |
| `docs/guia-finalizacao-externa-capcut-canva.md` | COMPLEMENTAR | Guia operacional de finalização externa. |
| `docs/guia-novo-nicho.md` | COMPLEMENTAR | Onboarding manual de tenant; scaffolder existe com ressalvas. |
| `docs/guia-operacional-titular.md` | CANONICO | Rotina diária/semanal do titular. |
| `docs/guia-painel-video-studio.md` | CANONICO | Guia de operação do Video Studio. |
| `docs/hermes/2026-10-18/BOT-MARCA-SALAO.md` | HISTORICO | Prompt/configuração datada Hermes/Postiz; regras vigentes em AGENTS.md. |
| `docs/hermes/2026-10-18/BOT-MULTITRACK-HUB.md` | HISTORICO | Prompt/configuração datada Hermes/Postiz; regras vigentes em AGENTS.md. |
| `docs/hermes/2026-10-18/GUIA-COMPLETO.md` | HISTORICO | Prompt/configuração datada Hermes/Postiz; regras vigentes em AGENTS.md. |
| `docs/hermes/2026-10-18/PROMPT-PARA-COLAR-NO-HERMES.md` | HISTORICO | Prompt/configuração datada Hermes/Postiz; regras vigentes em AGENTS.md. |
| `docs/hermes/2026-10-18/README.md` | HISTORICO | Prompt/configuração datada Hermes/Postiz; regras vigentes em AGENTS.md. |
| `docs/hermes/2026-10-19/ARTES-E-GITHUB-AUTONOMOS.md` | HISTORICO | Prompt/configuração datada Hermes/Postiz; regras vigentes em AGENTS.md. |
| `docs/hermes/2026-10-19/CORRECAO-LINKS-MARCA-SALAO.md` | HISTORICO | Prompt/configuração datada Hermes/Postiz; regras vigentes em AGENTS.md. |
| `docs/hermes/2026-10-19/CORRECAO-LINKS-MULTITRACK-HUB.md` | HISTORICO | Prompt/configuração datada Hermes/Postiz; regras vigentes em AGENTS.md. |
| `docs/hermes/2026-10-19/POSTIZ-CONFIGURACAO.md` | HISTORICO | Prompt/configuração datada Hermes/Postiz; regras vigentes em AGENTS.md. |
| `docs/hermes/2026-10-19/PROMPT-BOT-MARCA-SALAO.md` | HISTORICO | Prompt/configuração datada Hermes/Postiz; regras vigentes em AGENTS.md. |
| `docs/hermes/2026-10-19/PROMPT-BOT-MULTITRACK-HUB.md` | HISTORICO | Prompt/configuração datada Hermes/Postiz; regras vigentes em AGENTS.md. |
| `docs/hermes/2026-10-22/PROMPT-BOT-MARCA-SALAO.md` | HISTORICO | Prompt/configuração datada Hermes/Postiz; regras vigentes em AGENTS.md. |
| `docs/hermes/README.md` | HISTORICO | Prompt/configuração datada Hermes/Postiz; regras vigentes em AGENTS.md. |
| `docs/historico/2026-11-02-apresentacao-sistema-salao02.md` | HISTORICO | Aceite/registro de sessão; histórico preservado. |
| `docs/historico/2026-11-02-continuidade-merge-pr-2.md` | HISTORICO | Aceite/registro de sessão; histórico preservado. |
| `docs/historico/2026-11-02-continuidade-merge-pr-3.md` | HISTORICO | Aceite/registro de sessão; histórico preservado. |
| `docs/historico/2026-11-02-continuidade-merge-pr-4.md` | HISTORICO | Aceite/registro de sessão; histórico preservado. |
| `docs/historico/2026-11-12-alinhamento-entre-estacoes-checklist.md` | HISTORICO | Aceite/registro de sessão; histórico preservado. |
| `docs/historico/2026-11-12-governanca-armazenamento-limpeza-branches.md` | HISTORICO | Aceite/registro de sessão; histórico preservado. |
| `docs/historico/2026-11-14-biblioteca-midia-aceite.md` | HISTORICO | Aceite/registro de sessão; histórico preservado. |
| `docs/historico/2026-11-14-edicao-gravacoes-cortes-aceite.md` | HISTORICO | Aceite/registro de sessão; histórico preservado. |
| `docs/historico/2026-11-14-enquadramento-previa-montagem-aceite.md` | HISTORICO | Aceite/registro de sessão; histórico preservado. |
| `docs/historico/2026-11-14-exportacao-multiformato-aceite.md` | HISTORICO | Aceite/registro de sessão; histórico preservado. |
| `docs/historico/2026-11-15-clipes-api-aceite.md` | HISTORICO | Aceite/registro de sessão; histórico preservado. |
| `docs/historico/2026-11-15-conexoes-texto-imagem-aceite.md` | HISTORICO | Aceite/registro de sessão; histórico preservado. |
| `docs/historico/2026-11-15-entrada-mcp-planejamento-aceite.md` | HISTORICO | Aceite/registro de sessão; histórico preservado. |
| `docs/historico/2026-11-15-fila-producao-lote-aceite.md` | HISTORICO | Aceite/registro de sessão; histórico preservado. |
| `docs/historico/2026-11-15-modelos-variacoes-aceite.md` | HISTORICO | Aceite/registro de sessão; histórico preservado. |
| `docs/historico/2026-11-24-operacao-resultado-03-ns001.md` | HISTORICO | Aceite/registro de sessão; histórico preservado. |
| `docs/historico/2026-11-27-operacao-resultado-24.md` | HISTORICO | Aceite/registro de sessão; histórico preservado. |
| `docs/historico/2026-11-27-operacao-resultado-25.md` | HISTORICO | Aceite/registro de sessão; histórico preservado. |
| `docs/historico/2026-11-27-operacao-resultado-26.md` | HISTORICO | Aceite/registro de sessão; histórico preservado. |
| `docs/historico/README.md` | HISTORICO | Aceite/registro de sessão; histórico preservado. |
| `docs/homologacao/n004/NS001-HF-V11-PR-DRAFT.md` | HISTORICO | Registro datado de homologação; histórico. |
| `docs/homologacao/n004/NS001-HF-V11-REVISAO-VISUAL.md` | HISTORICO | Registro datado de homologação; histórico. |
| `docs/hyperframes-criativo/AVALIACAO-V3-V4.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/BACKLOG.md` | PENDENTE_DE_REVISAO | Backlog datado HF-004/005.9; nota AUD-01.1 no topo; aprovações humanas e licenças seguem abertas; revisão editorial pendente (P-09). |
| `docs/hyperframes-criativo/DESIGN-SYSTEM-MOTION.md` | REFERENCIA_TECNICA | Contrato/guia/design/referência técnica da frente criativa HyperFrames. |
| `docs/hyperframes-criativo/DIRECAO-CRIATIVA.md` | REFERENCIA_TECNICA | Contrato/guia/design/referência técnica da frente criativa HyperFrames. |
| `docs/hyperframes-criativo/EVIDENCIAS.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/GUARDRAILS-VISUAIS.md` | REFERENCIA_TECNICA | Contrato/guia/design/referência técnica da frente criativa HyperFrames. |
| `docs/hyperframes-criativo/GUIA-DO-OPERADOR.md` | REFERENCIA_TECNICA | Contrato/guia/design/referência técnica da frente criativa HyperFrames. |
| `docs/hyperframes-criativo/HANDOFF.md` | HISTORICO | Handoff datado da HF-005.2; banner AUD-01. |
| `docs/hyperframes-criativo/HF-005-4-RELATORIO-DESBLOQUEIO.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/HF-005-5-PROPOSTA-PR.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/HF-005-5-RELATORIO-CI-PRONTIDAO.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/HF-005-6-RELATORIO-RECUPERACAO-CI.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/HF-005-9-RELATORIO-DIAGNOSTICO-CI.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/HF-005-RELATORIO-HARDENING.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/HF-FIRST-02-RELATORIO-HOMOLOGACAO.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/HF-FIRST-02F-RELATORIO-INTEGRACAO.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/HF-FIRST-03-RELATORIO-CRIATIVO-IA.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/HF-FIRST-03F-RELATORIO-HOMOLOGACAO-REAL.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/HF-FIRST-03G-RELATORIO-FECHAMENTO.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/HF-FIRST-04-INVENTARIO.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/HF-FIRST-04-RELATORIO-MODO-AVANCADO.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/HF-FIRST-05-RELATORIO-INTEGRACAO-MODOS.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/HF-FIRST-05F-MATRIZ-DE-ACEITE.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/HF-FIRST-05F-RELATORIO-HOMOLOGACAO-OPERACIONAL.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/HF-FIRST-05G-MATRIZ-DE-ACEITE.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/HF-FIRST-05G-RELATORIO-FINALIZACAO-TECNICA.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/HF-FIRST-05H-MATRIZ-DE-ACEITE.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/HF-FIRST-05H-RELATORIO-CONSOLIDACAO-OPERACIONAL.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/HF-FIRST-05H1-RELATORIO.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/HF-FIRST-05H1R-ZOOM-B49.2.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/HF-FIRST-06A-LABORATORIO-CRIATIVO.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/HF-FIRST-06B-RELATORIO.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/HF-FIRST-06C-RELATORIO.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/HF-FIRST-06D-RELATORIO.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/HF-FIRST-06E-RELATORIO.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/INVENTARIO-RECURSOS.md` | REFERENCIA_TECNICA | Contrato/guia/design/referência técnica da frente criativa HyperFrames. |
| `docs/hyperframes-criativo/PLANO-DE-TESTES.md` | REFERENCIA_TECNICA | Contrato/guia/design/referência técnica da frente criativa HyperFrames. |
| `docs/hyperframes-criativo/PROVENIENCIA-MIDIAS-REEL-V4.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/README.md` | DESATUALIZADO | Snapshot HF-005.2 (30/11/2026); notas AUD-01/AUD-01.1 no topo apontam o estado vigente; conteúdo preservado; consolidação pendente (P-09). |
| `docs/hyperframes-criativo/REGISTRY-E-COMPONENTES.md` | REFERENCIA_TECNICA | Contrato/guia/design/referência técnica da frente criativa HyperFrames. |
| `docs/hyperframes-criativo/RELATORIO-QUALIDADE-HF004-1.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/REVISAO-INDEPENDENTE-PENDENCIAS.md` | HISTORICO | Revisão independente datada da HF-004.2 (28/11/2026); o próprio texto preserva a análise como histórico e aponta o relatório HF-005 como canônico. |
| `docs/hyperframes-criativo/SKILLS-E-COMPATIBILIDADE.md` | REFERENCIA_TECNICA | Contrato/guia/design/referência técnica da frente criativa HyperFrames. |
| `docs/hyperframes-criativo/STORYBOARD-REEL-V4.md` | REFERENCIA_TECNICA | Contrato/guia/design/referência técnica da frente criativa HyperFrames. |
| `docs/hyperframes-criativo/TEMPLATES.md` | REFERENCIA_TECNICA | Contrato/guia/design/referência técnica da frente criativa HyperFrames. |
| `docs/hyperframes-criativo/skills-proprias/brand-visual-compliance/SKILL.md` | REFERENCIA_TECNICA | Skill documental própria da frente criativa (espelho/registro). |
| `docs/hyperframes-criativo/skills-proprias/campaign-factory/SKILL.md` | REFERENCIA_TECNICA | Skill documental própria da frente criativa (espelho/registro). |
| `docs/hyperframes-criativo/skills-proprias/creative-director/SKILL.md` | REFERENCIA_TECNICA | Skill documental própria da frente criativa (espelho/registro). |
| `docs/hyperframes-criativo/skills-proprias/motion-quality-reviewer/SKILL.md` | REFERENCIA_TECNICA | Skill documental própria da frente criativa (espelho/registro). |
| `docs/hyperframes-criativo/skills-proprias/registry-scout/SKILL.md` | REFERENCIA_TECNICA | Skill documental própria da frente criativa (espelho/registro). |
| `docs/hyperframes-criativo/skills-proprias/storyboard-motion-director/SKILL.md` | REFERENCIA_TECNICA | Skill documental própria da frente criativa (espelho/registro). |
| `docs/migracao-hyperframes/ARQUITETURA-ALVO.md` | REFERENCIA_TECNICA | Arquitetura/contrato/runbook técnico da migração HyperFrames (HF-001). |
| `docs/migracao-hyperframes/ATUALIZACOES-E-ROLLBACK.md` | REFERENCIA_TECNICA | Arquitetura/contrato/runbook técnico da migração HyperFrames (HF-001). |
| `docs/migracao-hyperframes/CONTRATOS-E-ADAPTADORES.md` | REFERENCIA_TECNICA | Arquitetura/contrato/runbook técnico da migração HyperFrames (HF-001). |
| `docs/migracao-hyperframes/CRITERIOS-DE-ACEITE.md` | REFERENCIA_TECNICA | Arquitetura/contrato/runbook técnico da migração HyperFrames (HF-001). |
| `docs/migracao-hyperframes/CRONOLOGIA-OPERACOES.md` | HISTORICO | Relatório/cronologia/evidência datada da migração HyperFrames (HF-001/HF-006). |
| `docs/migracao-hyperframes/DECISOES-E-CONFLITOS.md` | REFERENCIA_TECNICA | Arquitetura/contrato/runbook técnico da migração HyperFrames (HF-001). |
| `docs/migracao-hyperframes/EVIDENCIAS.md` | HISTORICO | Relatório/cronologia/evidência datada da migração HyperFrames (HF-001/HF-006). |
| `docs/migracao-hyperframes/HF-006-HANDOFF.md` | HISTORICO | Relatório/cronologia/evidência datada da migração HyperFrames (HF-001/HF-006). |
| `docs/migracao-hyperframes/HF-006-RELATORIO-CONSOLIDACAO.md` | HISTORICO | Relatório/cronologia/evidência datada da migração HyperFrames (HF-001/HF-006). |
| `docs/migracao-hyperframes/INVENTARIO-DOCUMENTAL.md` | REFERENCIA_TECNICA | Arquitetura/contrato/runbook técnico da migração HyperFrames (HF-001). |
| `docs/migracao-hyperframes/INVENTARIO-FUNCIONAL.md` | REFERENCIA_TECNICA | Arquitetura/contrato/runbook técnico da migração HyperFrames (HF-001). |
| `docs/migracao-hyperframes/MATRIZ-DE-MIGRACAO.md` | REFERENCIA_TECNICA | Arquitetura/contrato/runbook técnico da migração HyperFrames (HF-001). |
| `docs/migracao-hyperframes/PLANO-DE-EXECUCAO.md` | REFERENCIA_TECNICA | Arquitetura/contrato/runbook técnico da migração HyperFrames (HF-001). |
| `docs/migracao-hyperframes/README.md` | COMPLEMENTAR | Entrada da documentação de migração HyperFrames (HF-001). |
| `docs/migracao-hyperframes/RELATORIO-MASTER.md` | HISTORICO | Relatório/cronologia/evidência datada da migração HyperFrames (HF-001/HF-006). |
| `docs/migracao-hyperframes/RUNBOOK-OPERACIONAL.md` | REFERENCIA_TECNICA | Arquitetura/contrato/runbook técnico da migração HyperFrames (HF-001). |
| `docs/operacao/MKT-BACKUP-01/06-RELATORIO-SEGURANCA.md` | HISTORICO | Dossiê datado MKT-BACKUP-01/01B; histórico sanitizado. |
| `docs/operacao/MKT-BACKUP-01/07-COMMITS-E-PUSHES.md` | HISTORICO | Dossiê datado MKT-BACKUP-01/01B; histórico sanitizado. |
| `docs/operacao/MKT-BACKUP-01/08-PULL-REQUESTS-E-MERGES.md` | HISTORICO | Dossiê datado MKT-BACKUP-01/01B; histórico sanitizado. |
| `docs/operacao/MKT-BACKUP-01/09-RESULTADOS-TESTES.md` | HISTORICO | Dossiê datado MKT-BACKUP-01/01B; histórico sanitizado. |
| `docs/operacao/MKT-BACKUP-01/10-VERIFICACAO-RECUPERACAO.md` | HISTORICO | Dossiê datado MKT-BACKUP-01/01B; histórico sanitizado. |
| `docs/operacao/MKT-BACKUP-01/11-PENDENCIAS-FORMATACAO.md` | HISTORICO | Dossiê datado MKT-BACKUP-01/01B; histórico sanitizado. |
| `docs/operacao/MKT-BACKUP-01/12-RELATORIO-FINAL-MKT-BACKUP-01B.md` | HISTORICO | Dossiê datado MKT-BACKUP-01/01B; histórico sanitizado. |
| `docs/operacao/MKT-BACKUP-01/13-FECHAMENTO-BK002-DESTINO-2026-12-10.md` | HISTORICO | Dossiê datado MKT-BACKUP-01/01B; histórico sanitizado. |
| `docs/operacao/MKT-BACKUP-01/README.md` | HISTORICO | Dossiê datado MKT-BACKUP-01/01B; histórico sanitizado. |
| `docs/operacao/RESTAURACAO-POS-FORMATACAO.md` | COMPLEMENTAR | Procedimento operacional de estação (restauração/runbook Windows); não autoriza execução. |
| `docs/operacao/RUNBOOK-HYPERFRAMES-WINDOWS.md` | COMPLEMENTAR | Procedimento operacional de estação (restauração/runbook Windows); não autoriza execução. |
| `docs/planejamento/FINALIZACAO-HYPERFRAMES-FIRST.md` | DESATUALIZADO | Plano datado 08–09/12/2026 com base antiga pinada (b8156c7b); nota AUD-01.1 no topo; revisão pendente (P-04/P-09). |
| `docs/planejamento/R001-changelog.md` | HISTORICO | Changelog datado da revisão R001. |
| `docs/planejamento/R001-formatos-sociais.md` | COMPLEMENTAR | Catálogo de formatos e regras; fonte de código em platform/src/output-profiles/rules.ts. |
| `docs/planejamento/R42-CONTRATO-PRESET.md` | PENDENTE_DE_REVISAO | R4.2 Fase F; código/schema/testes da fase estão na main (08c5806b ancestral), mas a branch feat/r42-presets-comerciais não foi integrada como um todo; aderência e decisão comercial pendentes (P-09/P-10). |
| `docs/planejamento/R42-DRIVER.md` | PENDENTE_DE_REVISAO | R4.2; contrato versionado na main (o histórico registra execução do driver), não reexecutado nesta auditoria; branch feat/r42-presets-comerciais não integrada como um todo; aderência e decisão comercial pendentes (P-09/P-10). |
| `docs/planejamento/R42-FASE-I.md` | PENDENTE_DE_REVISAO | R4.2 Fase I; artefatos presentes na main (dd8197d7 ancestral), mas a branch feat/r42-presets-comerciais não foi integrada como um todo; aderência e decisão comercial pendentes (P-09/P-10). |
| `docs/planejamento/R42-FASE-J.md` | PENDENTE_DE_REVISAO | R4.2 Fase J; artefatos presentes na main (30ae7f1f/dd8197d7 ancestrais), mas a branch feat/r42-presets-comerciais não foi integrada como um todo; aderência e decisão comercial pendentes (P-09/P-10). |
| `docs/planejamento/R42-FASE-N.md` | PENDENTE_DE_REVISAO | R4.2 Fase N; artefatos N.1–N.3 presentes na main (af8fd7ce/e891f7be ancestrais), N.4/N.5 não reverificados; branch feat/r42-presets-comerciais não integrada como um todo; aderência e decisão comercial pendentes (P-09/P-10). |
| `docs/planejamento/R42-PROPOSTA-GOVERNANCA-PRESETS.md` | REFERENCIA_TECNICA | R4.2 — proposta de governança para mudanças de presets (AUD-01.3/MS-INTEGRITY-1004); usa mecanismos existentes (registro descritivo, allowlist do tenant, expectativas independentes, testes e decisão explícita do titular), sem criar mecanismo paralelo; registra a reconciliação do V2 Compact, o órfão retido como pendência e os limites de `--skip-check`. |
| `docs/planejamento/TEMPORAL-01-piloto-de-orquestracao.md` | COMPLEMENTAR | Especificação do piloto; caminho consumido por workflow CI (não mover). |
| `docs/planejamento/TEMPORAL-02-validacao-de-composition.md` | PENDENTE_DE_REVISAO | PRD/proposta em revisão com fatias integradas; nota AUD-01.1 no topo; revisão pendente (P-09/P-10). |
| `docs/rastreio-utm.md` | CANONICO | Convenções UTM; referência textual consumida por tools/campaign_calendar.py (não mover). |
| `marcas/marcasalao/comfyui/FLUXO-COMPLETO-MARCA-SALAO.md` | COMPLEMENTAR | Runbook/guia de integração de marca (escopo e estação próprios). |
| `marcas/marcasalao/comfyui/HERMES-POSTIZ.md` | COMPLEMENTAR | Runbook/guia de integração de marca (escopo e estação próprios). |
| `marcas/marcasalao/comfyui/README.md` | COMPLEMENTAR | Runbook/guia de integração de marca (escopo e estação próprios). |
| `marcas/marcasalao/posts/2026-10-18-apresentacao-agendamento/README.md` | HISTORICO | Registro histórico de publicação da marca. |
| `marcas/marcasalao/posts/2026-10-18-como-funciona-agendamento/README.md` | HISTORICO | Registro histórico de publicação da marca. |
| `marcas/marcasalao/posts/2026-10-18-gestao-financeira/README.md` | HISTORICO | Registro histórico de publicação da marca. |
| `marcas/marcasalao/posts/2026-10-18-organizacao-agenda-equipe/README.md` | HISTORICO | Registro histórico de publicação da marca. |
| `marcas/marcasalao/posts/2026-10-19-escolha-servico-profissional-horario/README.md` | HISTORICO | Registro histórico de publicação da marca. |
| `marcas/marcasalao/posts/2026-10-20-antes-de-abrir-organize-o-dia/README.md` | HISTORICO | Registro histórico de publicação da marca. |
| `marcas/marcasalao/posts/2026-10-20-atendimento-comeca-com-escuta/README.md` | HISTORICO | Registro histórico de publicação da marca. |
| `marcas/marcasalao/posts/2026-10-20-portfolio-fiel-sem-filtros/README.md` | HISTORICO | Registro histórico de publicação da marca. |
| `marcas/marcasalao/posts/2026-10-22-cuidados-apos-atendimento-previa/README.md` | HISTORICO | Registro histórico de publicação da marca. |
| `marcas/marcasalao/posts/2026-10-22-feedback-que-vira-melhoria-bot/README.md` | HISTORICO | Registro histórico de publicação da marca. |
| `marcas/marcasalao/posts/2026-10-22-financeiro-quadrado-v4-aprovado/README.md` | HISTORICO | Registro histórico de publicação da marca. |
| `marcas/marcasalao/posts/2026-10-22-imprevistos-avise-com-clareza/README.md` | HISTORICO | Registro histórico de publicação da marca. |
| `marcas/marcasalao/posts/2026-10-24-fidelizacao-cliente-recorrente/README.md` | HISTORICO | Registro histórico de publicação da marca. |
| `marcas/marcasalao/posts/2026-10-25-servicos-sem-duvidas/README.md` | HISTORICO | Registro histórico de publicação da marca. |
| `marcas/marcasalao/posts/2026-10-30-orientacao-chegada-salao/README.md` | HISTORICO | Registro histórico de publicação da marca. |
| `marcas/marcasalao/posts/2026-10-31-conforto-tambem-e-cuidado/README.md` | HISTORICO | Registro histórico de publicação da marca. |
| `marcas/marcasalao/posts/2026-11-01-troca-profissional-combinado/README.md` | HISTORICO | Registro histórico de publicação da marca. |
| `marcas/multitrackhub/comfyui/HERMES-POSTIZ-MULTITRACKHUB.md` | COMPLEMENTAR | Runbook/guia de integração de marca (escopo e estação próprios). |
| `marcas/multitrackhub/comfyui/POSTIZ-LIMPEZA-POS-PUBLICACAO.md` | COMPLEMENTAR | Runbook/guia de integração de marca (escopo e estação próprios). |
| `marcas/multitrackhub/comfyui/README.md` | COMPLEMENTAR | Runbook/guia de integração de marca (escopo e estação próprios). |
| `marcas/multitrackhub/identidade-visual/README.md` | COMPLEMENTAR | Runbook/guia de integração de marca (escopo e estação próprios). |
| `marcas/multitrackhub/posts/2026-10-17-apresentacao/README.md` | HISTORICO | Registro histórico de publicação da marca. |
| `marcas/multitrackhub/posts/2026-10-17-como-funcionam-rateios/README.md` | HISTORICO | Registro histórico de publicação da marca. |
| `marcas/multitrackhub/posts/2026-10-19-prepare-seu-ensaio/README.md` | HISTORICO | Registro histórico de publicação da marca. |
| `marcas/multitrackhub/posts/2026-10-20-ajuda-e-contato/README.md` | HISTORICO | Registro histórico de publicação da marca. |
| `marcas/multitrackhub/posts/2026-10-20-busca-no-catalogo/README.md` | HISTORICO | Registro histórico de publicação da marca. |
| `marcas/multitrackhub/posts/2026-10-22-nomes-claros-nas-pistas/README.md` | HISTORICO | Registro histórico de publicação da marca. |
| `marcas/multitrackhub/posts/2026-10-23-assinatura-premium/README.md` | HISTORICO | Registro histórico de publicação da marca. |
| `marcas/multitrackhub/posts/2026-10-25-controle-mixagem/README.md` | HISTORICO | Registro histórico de publicação da marca. |
| `marcas/multitrackhub/posts/2026-10-30-previa-30-segundos/README.md` | HISTORICO | Registro histórico de publicação da marca. |
| `marcas/multitrackhub/posts/2026-10-31-ensaie-as-transicoes/README.md` | HISTORICO | Registro histórico de publicação da marca. |
| `marcas/multitrackhub/posts/2026-11-01-bpm-tom/README.md` | HISTORICO | Registro histórico de publicação da marca. |
| `memory/common/_rules/referencias-publicadas-recentes.md` | COMPLEMENTAR | Regra de referências publicadas recentes; complementa AGENTS.md. |
| `orchestration/temporal/README.md` | REFERENCIA_TECNICA | README técnico do piloto TEMPORAL-01. |
| `orchestration/temporal/docs/TEMPORAL-02-ELEPHANT-GOLDFISH.md` | REFERENCIA_TECNICA | Registro técnico do piloto Temporal/Elephant-Goldfish. |
| `platform/README.md` | REFERENCIA_TECNICA | README técnico do núcleo TypeScript; fonte técnica do módulo. |
| `renderers/hyperframes/README.md` | REFERENCIA_TECNICA | README técnico do runtime HyperFrames. |
| `renderers/hyperframes/TEMPLATE.md` | REFERENCIA_TECNICA | Template técnico do runtime HyperFrames. |
| `templates/CAMPAIGN_TEMPLATE.md` | COMPLEMENTAR | Template de campanha; regras vigentes em AGENTS.md/WORKFLOW.md. |
| `templates/story_reel_vertical/AGENTS.md` | COMPLEMENTAR | Alinhado na AUD-01.1 (22/12/2026) ao VIDEO CLEAN (MKT-VIDEO-002): sem áudio, sem legenda narrativa queimada, sem SRT por padrão, narração TXT separada e áreas seguras; conflito P-07 resolvido. |
| `templates/story_reel_vertical/CLAUDE.md` | COMPLEMENTAR | Convertido na AUD-01.1 (22/12/2026) em ponte resumida para o AGENTS.md da pasta; deixou de ser cópia idêntica/duplicada e conflitante com VIDEO CLEAN (P-07 resolvido). |
| `templates/youtube_horizontal/AGENTS.md` | COMPLEMENTAR | Alinhado na AUD-01.1 (22/12/2026) ao VIDEO CLEAN (MKT-VIDEO-002): sem áudio, sem legenda narrativa queimada, sem SRT por padrão, narração TXT separada e áreas seguras; conflito P-07 resolvido. |
| `templates/youtube_horizontal/CLAUDE.md` | COMPLEMENTAR | Convertido na AUD-01.1 (22/12/2026) em ponte resumida para o AGENTS.md da pasta; deixou de ser cópia idêntica/duplicada e conflitante com VIDEO CLEAN (P-07 resolvido). |
| `tenants/clinica-vital/campaigns/README.md` | COMPLEMENTAR | Índice completado na AUD-01.1 (22/12/2026) conforme os três JSONs da pasta: inclui camp-clinica-vital-002.json; JSONs e configurações intactos (P-07 resolvido). |
| `tenants/estudio-flow/campaigns/README.md` | COMPLEMENTAR | Índice conferido na AUD-01.1 (22/12/2026) contra os dois JSONs; linguagem de .srt marcada como campanha legada, com VIDEO CLEAN para novas produções; JSONs intactos (P-07 resolvido). |
| `tenants/marca-salao/campaigns/README.md` | COMPLEMENTAR | Índice criado na AUD-01.1 (22/12/2026) conforme os dois JSONs da pasta (antes só 'Espaço reservado'); JSONs intactos (P-07 resolvido). |
| `tenants/marca-salao/frame.md` | CANONICO | Design system de vídeo do tenant (frontmatter normativo). |
| `tenants/meu-salao/campaigns/README.md` | COMPLEMENTAR | Índice criado na AUD-01.1 (22/12/2026) conforme os três JSONs da pasta (antes só 'Espaço reservado'); JSONs intactos (P-07 resolvido). |
| `tenants/multitrack-hub/campaigns/README.md` | COMPLEMENTAR | Índice completado na AUD-01.1 (22/12/2026) com os quatro JSONs (inclui camp-multitrack-hub-002.json); seção de renderização com áudio marcada como pipeline legado, com VIDEO CLEAN para novas produções; JSONs intactos (P-07 resolvido). |
| `tenants/multitrack-hub/frame.md` | CANONICO | Design system de vídeo do tenant (frontmatter normativo). |
| `tools/produce/README.md` | REFERENCIA_TECNICA | Guia/contrato técnico do Video Studio; fonte técnica do módulo. |
| `tools/produce/studio-delivery-verification.md` | REFERENCIA_TECNICA | Guia/contrato técnico do Video Studio; fonte técnica do módulo. |
| `tools/produce/studio-preflight.md` | REFERENCIA_TECNICA | Guia/contrato técnico do Video Studio; fonte técnica do módulo. |
| `tools/produce/studio-work-backup.md` | REFERENCIA_TECNICA | Guia/contrato técnico do Video Studio; fonte técnica do módulo. |
| `tools/render/README.md` | REFERENCIA_TECNICA | README técnico do render local e determinismo. |
| `videos_brutos/README.md` | COMPLEMENTAR | Guia de pasta/formato editorial. |

| `docs/engenharia-contexto/AUD-02-4B-PILOTO-E-BENCHMARKS.md` | HISTORICO | Relatório datado da AUD-02.4B (MS-PILOT-2006): piloto de recuperação de contexto com linha de base textual, índice SQLite FTS5, Serena e estratégia combinada; cenários B01–B12, testes S01–S20, estabilidade prolongada, precisão/recall, custo de contexto e recomendação arquitetural. |
| `docs/engenharia-contexto/AUD-02-4B-R1-CORRECAO-CI.md` | HISTORICO | Relatório datado da AUD-02.4B-R1 (MS-PILOT-CI-2007): causa raiz da falha de CI do piloto (importação de teste sob o runner), correção, regressões permanentes, diagnóstico sanitizado no runner/release_check, revisão do indexador/Serena/métricas e prova de portabilidade. |
| `docs/engenharia-contexto/AUD-02-4C-ARQUITETURA.md` | HISTORICO | Relat?rio central da AUD-02.4C (MS-ARCH-CONTEXT-2008, 24/12/2026): consolida??o das auditorias AUD-01 a AUD-02.4B-R1, revis?o D1?D41, benchmarks pareados, tokens medidos, concorr?ncia S11/S12, regress?o S21?S40, estabilidade, portabilidade e proposta arquitetural; branch experimental, n?o integrada ? main. |
| `docs/engenharia-contexto/DECISOES-CONTEXTO.md` | COMPLEMENTAR | Matriz consolidada D1?D41 em 20 itens (17 decis?es ativas do titular + 3 ratifica??es), com classifica??es, evid?ncias, benef?cio/risco/custo/alternativa/aceite; recomenda??es t?cnicas sem aprova??o formal. |
| `docs/decisoes/CTX-ADR-001-ENGENHARIA-CONTEXTO.md` | PENDENTE_DE_REVISAO | ADR proposta para a arquitetura de engenharia de contexto e continuidade entre IDEs; estado `PROPOSTA_PARA_APROVACAO`, aguarda delibera??o do titular e n?o autoriza integra??o autom?tica. |
