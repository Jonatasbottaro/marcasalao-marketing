# Continuidade HF-004 para outra IDE

> **Registro histórico (nota AUD-01, 22/12/2026).** Este documento descreve a retomada da
> HF-004 em 28/11/2026 e foi preservado como histórico (`HISTORICO`). O protocolo vigente
> para qualquer IDE/estação está em [CONTINUIDADE-ENTRE-IDES.md](CONTINUIDADE-ENTRE-IDES.md);
> o estado atual está no topo de [ESTADO-ATUAL.md](ESTADO-ATUAL.md). Este arquivo não é
> instrução de retomada nem autorização.

Documento mestre de retomada. **Escopo:** permitir que outra estação ou IDE continue a
Operação HyperFrames (HF-001 → HF-004.2) sem depender da memória da sessão que o escreveu.
Este arquivo **não** autoriza retomar comandos, publicar, agendar, fazer deploy, merge ou
commit. `docs/hyperframes-criativo/HANDOFF.md` continua o handoff técnico da rodada
HF-004.1; esta página é o nível acima: estado, pendências, artefatos locais e ordem de
retomada.

## A. Identificação

| Item | Valor verificado em 28/11/2026 |
|---|---|
| Remoto | `https://github.com/Jonatasbottaro/marcasalao-marketing.git` (`origin`) |
| Branch de trabalho | `codex/hyperframes-creative-hf004` |
| HEAD local = HEAD remoto | em dia com o push da HF-004.2 a partir de `c1bcc543b1bc90a36388dad13eed1da1b8c7c83d` (podem existir commits documentais posteriores; confirmar com `git rev-parse HEAD` e `git status --short --branch`). Base técnica da campanha: `296c130aa0d227b18926d332eae6685a6e7fa7f0` |
| Upstream | `origin/codex/hyperframes-creative-hf004` (sem divergência) |
| Base da rodada HF-004.1 | `75f8ca9add3c9f41703f9444610514c3939efef0` |
| Ancestralidade | `git merge-base` com `codex/hyperframes-core-migration` = `75f8ca9` |
| `main` | `7f1c7ffd9d197e380c6a77a239a1a234d18bda57` — **não tocada** por HF-001 a HF-004.2 |
| Runtime | HyperFrames e `@hyperframes/producer` **0.9.103** (fixado) |
| Worktree desta entrega | `<RAIZ>/.workspace/worktrees/hf004` |
| Classificação da campanha v4 | **PARCIAL — rascunho interno** (aprovações humanas `false`) |

Comandos para reconstituir o estado em qualquer estação (a raiz é a do checkout local):

```bash
ROOT="$(git rev-parse --show-toplevel)"
git fetch origin --prune
git rev-parse origin/codex/hyperframes-creative-hf004   # esperado: c1bcc54… ou posterior
git log --oneline 75f8ca9..origin/codex/hyperframes-creative-hf004
git worktree list --porcelain
```

## B. Resumo executivo

O HyperFrames é o motor audiovisual principal (decisão MKT-VIDEO-003) e tem uma campanha v4
completa produzida na branch: Reel 1080×1920/24 s/30 fps sem áudio, post 4:5 e quatro cards
1:1, seis skills operacionais, ficha de componentes registry, templates reutilizáveis e
integração nativa com o Video Studio (inventário SHA-256, snapshot congelado, staging,
divergência, linhagem, retry). A suíte ampla terminou **75 testes, 0 falhas, 1 skip, exit 0**
e o ZIP portátil final foi construído do HEAD commitado e verificado por um veredito externo.

**Nada está liberado comercialmente.** As três aprovações humanas (visual, editorial,
comercial) continuam `false`, a interação por clique/captura no navegador do Studio nunca foi
executada (viewport nativo indisponível), a decisão tipográfica Arial × Arimo está em aberto
e três achados de uma revisão independente estão registrados sem correção
([RIP-01/RIP-02/RIP-03](../hyperframes-criativo/REVISAO-INDEPENDENTE-PENDENCIAS.md)). A
branch também ainda não tem estratégia de integração com `codex/hyperframes-core-migration`
nem com a `main`.

## C. Arquitetura vigente

- **Contrato de decisão:** [MKT-VIDEO-003](../decisoes/MKT-VIDEO-003-hyperframes-motor-principal.md)
  (motor principal, sem fallback silencioso), [MKT-VIDEO-002](../decisoes/MKT-VIDEO-002-video-clean-narracao-separada.md)
  (VIDEO CLEAN), [MKT-VIDEO-001](../decisoes/MKT-VIDEO-001-producao-modular.md) e
  [MKT-PIPELINE-001](../decisoes/MKT-PIPELINE-001-pipeline-criativo-modular.md).
- **Política de motor no Studio:** `DEFAULT_RENDERER_ADAPTER='ffmpeg'` e
  `PREFERRED_RENDERER_ADAPTER='hyperframes'`. HyperFrames é escolhido implicitamente apenas
  quando o tenant tem `frame.md` + `brand-kit.json` + `guardrails.json`; escolha explícita do
  operador prevalece; trabalho antigo não é convertido; tenant incompleto é recusado.
- **Runtime:** HyperFrames 0.9.103 em `renderers/hyperframes/`, com `config/env.sh` de
  confinamento (HOME/USERPROFILE, TEMP/TMP/TMPDIR, npm, Puppeteer, XDG, fontes, rede da
  página, FFmpeg portável) e wrappers `scripts/hf.sh`, `scripts/hf-project.sh`,
  `scripts/hf-adapter.sh`. Os wrappers aceitam `HYPERFRAMES_TASK` (padrão `hf001`), validado
  como componente simples de nome, sem caminho nem `..`.
- **Adaptador:** `renderers/hyperframes/adapter/` — contratos → composição materializada →
  `check` → render → `ffprobe`. Guarda de VIDEO CLEAN por `ffprobe` (0 faixas de áudio).
  Contenção de caminhos: `contained()` (realpath) em `native-project.mjs` e
  `assertInsideRoot()` (só `path.resolve`) em `hf_adapter.mjs` — diferença registrada como
  RIP-01.
- **Projeto nativo no Studio:** caminho relativo, `index.html`, hash do inventário
  SHA-256 na allowlist técnica `internal-draft` do tenant. Alterar qualquer byte exige nova
  revisão técnica e atualização da allowlist; isso **não** é aprovação visual, editorial ou
  comercial.
- **VIDEO CLEAN:** MP4 sem faixa de áudio, sem legenda narrativa queimada, sem SRT por
  padrão (`artifact-text` → 400, `/media` → 404 no modo clean), narração PT-BR em TXT
  separado (`kind=narration`). Títulos, chips, badges e CTA são textos gráficos editoriais
  permitidos. Caminho legado (legendas + SRT) preservado para campanhas antigas.
- **FFmpeg:** permanece default legado e fallback **explícito**; a exportação HyperFrames
  nunca cai silenciosamente para FFmpeg. Fábrica legada (`preset_runner`/`factory_cli`)
  congelada.
- **Registry:** itens instalados com hash no lock; **ausência de licença declarada por item
  não é autorização comercial** — ver §G.5.

## D. Implementações realizadas (HF-001 → HF-004.2)

Linha do tempo completa, com commits, testes e bloqueios por rodada:
[../migracao-hyperframes/CRONOLOGIA-OPERACOES.md](../migracao-hyperframes/CRONOLOGIA-OPERACOES.md).
Em uma linha:

| Rodada | Resultado |
|---|---|
| HF-001 | Migração F0–F18 concluída na branch; runtime, adaptador, fila, templates, stills, piloto, determinismo, gate rascunho. |
| HF-002 | Rótulo da comparação F13 corrigido (47 s = NS-001 v2/Resultado 08). |
| HF-003.3 | Scripts de teste portáveis (worktree + checkout principal). |
| HF-003.4/3.5 | Concorrência provada, seletor visual de motor, exportação HyperFrames pela interface. |
| HF-003.6/3.7 | Fechamento técnico, suítes reexecutadas, ZIP visual revalidado, incidente de portabilidade tratado. |
| HF-004 | Campanha v4 produzida; **sem commit próprio**; bloqueios apurados. |
| HF-004.1 | Resgate + correções + integração nativa ao Studio + regressão verde + 3 commits + push + ZIP final verificado. |
| HF-004.2 | Fechamento documental desta estação, achados da revisão independente registrados, inventário de artefatos, retomada preparada. |

## E. Estado atual (o que é fato verificado nesta estação)

| Item | Estado |
|---|---|
| Árvore da worktree `hf004` | Limpa antes dos commits documentais desta rodada (`git status --short` vazio) |
| Reel canônico técnico | `.workspace/tmp/hf004/output/reel-v4-final-reconciled.mp4` — SHA-256 `058c88277ac669d2edebacd26866137316f8dabc1bcdbd195abff8e6b6fa7dff`; H.264, 1080×1920, 30 fps, 24 s, 720 frames, **0 faixas de áudio** |
| Hash nativo do projeto | `db2ffe0ac8fcc7060df57688a60f5b5eadde6cf3ccd198b3b5305cb7dcd4d1c4` (23 arquivos) |
| MP4 anterior | `.workspace/tmp/hf004/output/reel-v4-final.mp4` — `925fd444ee5a0231d78ace30da3e716d27523fedde6b7e066c660d3fa563941e` (histórico, preservado) |
| Equivalência entre renders v4 | PSNR médio 64,576685 dB; SSIM All 0,999800; dez pares inspecionados — **não** é aprovação estética |
| Cinco stills versionados | `renderers/hyperframes/deliverables/` — post `0436687e…7f3e`; cards `201baa8e…`, `224a3241…`, `5d631607…`, `e7dd7143…` |
| Regressão ampla | 75 testes, 0 falhas, 1 skip (symlink/privilégio Windows), exit 0 — `regression-native-08.log` |
| B11 | **Resolvido**: leitura de subprocesso com `encoding="utf-8", errors="replace"`; nenhum `UnicodeDecodeError` no log final |
| ZIP final | `hyperframes-hf004-1-campaign-v4-final.zip` — 12.157.887 bytes, 153 entradas, SHA-256 `8e62383e5365865bad452468f415be8cc02cff2b5ae53c1200dd7d61e526a61d`; veredito externo `ok=true` |
| ZIP preliminar | `hyperframes-hf004-1-campaign-v4.zip` — 12.151.833 bytes, SHA-256 `c2f2b508…dc362f2` (preservado; **não** é o hash final) |
| Aprovações humanas | visual `false`, editorial `false`, comercial `false` |
| Interface do Studio | estrutura, console e rede verificados; clique/captura **não** executados (`NATIVE_BROWSER_VIEWPORT_UNAVAILABLE`) |
| Tipografia | Arimo local = desvio temporário documentado; Arial bold é a norma do tenant |
| Integração Git | Sem merge; sem PR formal criado; `gh` indisponível nesta estação |

## F. Testes — evidência histórica, com ambiente

Cada linha é uma execução **daquela base e naquele ambiente**; não é prova universal.

| Evidência | Resultado | Observação |
|---|---|---|
| `regression-native-08.log` | 75 testes, `OK (skipped=1)`, exit 0 | Windows; o skip é o teste de symlink por privilégio |
| `check-v4-strict-current.json` | `ok=true`, zero erros | `film_silent` + `audio_none` são esperados em VIDEO CLEAN; não adicionar áudio para removê-los |
| `studio-native-e2e-05.json` | `ok=true` | backend/E2E nativo; não cobre interação visual por clique |
| `focused-planning-e2e-02.log` | 1 teste, OK, 28,959 s | caso que expunha a herança de renderer em fixture legado |
| smoke / adapter-smoke / determinismo | exit 0 | `adapter-smoke-final.log`, `determinism-hf004-01.log` |
| Skills | 12/12 aprovadas, exit 0 | seis skills operacionais reconhecidas |
| Registry | 13 checks, 14 limitações; variantes A/B renderizadas com 0 áudio | `typewriter` e `inline-highlight` consumidos; `push-in`, `ui-focus-zoom`, `logo-sting` experimentais |
| `package-hf004-1-final-verification.json` | `ok=true`, 15 checagens, 15/15 itens | ZIP extraído isoladamente e verificado offline |
| Tentativas mortas/vermelhas | **descartadas como evidência**, preservadas em `archives/hyperframes-hf004/regression-attempts/` | a tentativa poluída pelo `llm-config.json` órfão não conta como resultado |

Nenhuma suíte longa foi reexecutada na HF-004.2 (escopo documental). Não há revisão de
segurança formal: os três achados são inspeção estática não reproduzida.

## G. Problemas pendentes

### G.1 Achados da revisão independente (detalhe canônico na página própria)

[RIP-01 (alta), RIP-02 (média), RIP-03 (baixa)](../hyperframes-criativo/REVISAO-INDEPENDENTE-PENDENCIAS.md)
— **nenhum corrigido e nenhum reproduzido nesta IDE.** Resumo de uma linha:

- RIP-01: `assertInsideRoot()` compara caminhos sem `realpath`; escape por symlink possível.
- RIP-02: a varredura estática de dependências externas não cobre requisições montadas em runtime.
- RIP-03: `data:`/`blob:` caem no ramo de arquivo local e são rejeitados como asset ausente.

### G.2 Pendências humanas e técnicas

| # | Pendência | Estado | Quem decide |
|---|---|---|---|
| 1 | Aprovação estética do Reel `058c8827…f7dff`, dos cinco PNGs, da transição de 16 s, da legibilidade móvel, da UI financeira, do CTA, do crop e da identidade demonstrativa | **PENDENTE** | titular (visão humana) |
| 2 | Revisão editorial e comercial da versão exata | **PENDENTE** | titular |
| 3 | Arial normativa × Arimo local | **PENDENTE** — não alterar a fonte antes da decisão | titular |
| 4 | Teste visual interativo do Studio (clique/captura) | **PENDENTE** — E2E estrutural concluído; bloqueado por `NATIVE_BROWSER_VIEWPORT_UNAVAILABLE` | estação com viewport visível |
| 5 | Licenças dos componentes do registry e dos assets | **PENDENTE** — o lock não guarda licença/versão/commit por item; licença Apache-2.0 do runtime **não** se estende aos itens. **Não classificar ausência de licença declarada como autorização comercial.** | titular / fonte upstream |
| 6 | CI multiplataforma | **PENDENTE** — a regressão de 75 testes foi executada **no Windows**. O skip é específico de Windows. Nada prova hoje o resultado em Ubuntu/GitHub Actions; `.github/workflows/hyperframes-validation.yml` é rascunho `workflow_dispatch`. **Não afirmar compatibilidade multiplataforma sem evidência atual.** | titular ao promover o gate |
| 7 | Integração Git da branch | **PENDENTE** — `codex/hyperframes-creative-hf004` depende de `codex/hyperframes-core-migration` (merge-base `75f8ca9`); nenhuma PR formal, rebase ou merge foi feito. Definir ordem (HF-001 → HF-004) e escopo de PRs é decisão do titular. | titular |

## H. Próxima execução recomendada (ordem segura)

1. `git fetch origin --prune` e conferir `origin/codex/hyperframes-creative-hf004` =
   `296c130` (ou o HEAD documental mais recente desta entrega).
2. Ler esta página, [../hyperframes-criativo/HANDOFF.md](../hyperframes-criativo/HANDOFF.md),
   [../hyperframes-criativo/BACKLOG.md](../hyperframes-criativo/BACKLOG.md) e
   [../hyperframes-criativo/REVISAO-INDEPENDENTE-PENDENCIAS.md](../hyperframes-criativo/REVISAO-INDEPENDENTE-PENDENCIAS.md).
3. Resolver primeiro a **revisão humana** (G.2.1/2): abrir os cinco PNGs e frames do Reel.
   Gates verdes não substituem isso.
4. Decidir Arial × Arimo (G.2.3) antes de qualquer regeneração de mídia.
5. Se houver viewport nativo visível, executar a interação do Studio (G.2.4) — sem contornar
   a limitação por script.
6. Reproduzir (ou refutar) RIP-01 em sandbox com symlink/junction, Windows e Ubuntu, antes de
   corrigir. Só então escrever a correção com testes negativos.
7. Atender RIP-03 (política de protocolos explícita) junto com RIP-02 (comprovar o bloqueio
   de rede em runtime), na mesma revisão de `native-project.mjs`.
8. Levantar a prova de licença por item do registry (G.2.5) ou marcar os itens como
   não utilizáveis comercialmente.
9. Executar a suíte em Ubuntu/GitHub Actions (G.2.6) somente com autorização; separar o que é
   específico de Windows.
10. Discutir a estratégia de integração das branches (G.2.7) com o titular. **Não fazer merge
    por iniciativa própria**, nem publicar, agendar ou implantar.

## I. Restrições que continuam valendo

- Escopo desta rodada: **somente documentação e contexto/handoff**.
- Proibido: merge, alteração da `main`, deploy, publicação de campanhas, instalação de
  dependências, atualização do HyperFrames, renders longos, reconstrução do projeto, mudança
  de código de aplicação, `git reset --hard`, `git clean -fd`, descarte de alterações,
  force push, modificação de worktrees de outros agentes, apagamento de caches/evidências sem
  necessidade, alteração de credenciais e criação de novas campanhas.
- `autoPublish` permanece falso; nada foi publicado ou agendado.
- Regras de raiz, `.workspace/`, worktrees, downloads e handoff do `AGENTS.md` na íntegra.
- Alterações de código **não commitadas** de outros agentes pertencem a outras linhas de
  trabalho: preservar, registrar a existência, não incluir em commits documentais.

## J. Artefatos locais (não versionados) — inventário

**O GitHub não contém necessariamente os MP4s, ZIPs, logs e outros arquivos ignorados de
`.workspace/`.** `.workspace/` é ignorada localmente por `<RAIZ>/.git/info/exclude` e não
sincroniza entre estações. Nesta estação os arquivos existem em disco; em outra estação, só
existem após a transferência declarada abaixo. Antes de registrar estes valores, cada hash foi
recomputado nesta sessão com `sha256sum`.

Caminhos relativos a `<RAIZ>/.workspace/worktrees/hf004/.workspace/`:

> Nesta estação o `git rev-parse --show-toplevel` do checkout de trabalho **é a própria
> worktree** `…/.workspace/worktrees/hf004`, e é sob ela que `.workspace/` da tarefa existe
> (`logs/hf004/`, `tmp/hf004/`, `archives/hyperframes-hf004/`). O `.workspace/` do checkout
> principal **não** contém esses arquivos. Ao transferir, copiar para o mesmo caminho
> relativo da worktree na estação de destino, não para a raiz principal.

| Artefato | Caminho relativo | SHA-256 | Tamanho | Papel | Necessário à continuidade | Versionado | Reprodutível | Recomendar transferência |
|---|---|---|---:|---|---|---|---|---|
| ZIP final da campanha | `archives/hyperframes-hf004/hyperframes-hf004-1-campaign-v4-final.zip` | `8e62383e5365865bad452468f415be8cc02cff2b5ae53c1200dd7d61e526a61d` | 12.157.887 B | Entrega portátil testada (153 entradas, 15/15 itens) | Sim | Não | Sim (empacotador da rodada) | **Sim** |
| ZIP preliminar | `archives/hyperframes-hf004/hyperframes-hf004-1-campaign-v4.zip` | `c2f2b5084947d4f84fc7ebd02b74b44c36060f72ec9a6473a0b3049e5dc362f2` | 12.151.833 B | Estado anterior à correção de empacotamento | Histórico | Não | Não (substituído) | Não |
| ZIP da HF-004 | `archives/hyperframes-hf004/hyperframes-hf004-campaign-v4.zip` | `0397cf64a399ddc298f472ba26136e55b94a01ddbc53602168a6929210a01b4c` | 6.448.025 B | Pacote preliminar da primeira rodada | Histórico | Não | Não | Não |
| Veredito externo do ZIP final | `logs/hf004/package-hf004-1-final-verification.json` | `5af4be391089a5be58206bd24f60959726aa6d3f34ce723afc5b5142d57ba895` | ~3,6 KB | Prova `ok=true` vinculada ao HEAD `296c130`; fica **fora** do ZIP para evitar autorreferência | **Sim** | Não | Sim | **Sim** |
| Reel canônico | `tmp/hf004/output/reel-v4-final-reconciled.mp4` | `058c88277ac669d2edebacd26866137316f8dabc1bcdbd195abff8e6b6fa7dff` | 5.309.366 B | MP4 revisado pela aprovação humana | Sim | Não | Sim (render 0.9.103) | **Sim** |
| MP4 anterior | `tmp/hf004/output/reel-v4-final.mp4` | `925fd444ee5a0231d78ace30da3e716d27523fedde6b7e066c660d3fa563941e` | 5.305.341 B | Histórico da reconciliação | Não | Não | Não | Não |
| Regressão ampla final | `logs/hf004/regression-native-08.log` | `3f1a71874c5ed88072d3463724ea89874b5ae881333bfd2fb9ec8faba6d196ea` | ~1 MB | 75 testes, `OK (skipped=1)`, exit 0 | Sim | Não | Não (temporal) | **Sim** |
| Tentativas de regressão descartadas | `archives/hyperframes-hf004/regression-attempts/` | — | 121 KB | Evidência de que a tentativa vermelha/interrompida **não** foi aceita | Histórico | Não | Não | Opcional |
| Comparação HF-003.6 × HF-004 | `tmp/hf004/comparison-hf0036-hf004/` | — | 18 MB | 20 frames, 10 pranchas, contact sheet | Ajuda a revisão humana | Não | Sim | **Sim** |
| Stills de snapshot v4 | `tmp/hf004/snapshots-v4-final/` | — | 12 MB | Frames inspecionados do Reel | Ajuda a revisão humana | Não | Sim | Opcional |
| Provas de registry | `tmp/hf004/registry-render/` | — | 6,3 MB | Variantes A/B renderizadas | Referência | Não | Sim | Opcional |
| Extração verificada do ZIP final | `tmp/hf004/package-hf004-1-final-extraction/` | — | 14 MB | Prova de que o ZIP abre isolado e passa no `check` offline | Transitório | Não | Sim (re-extrair) | Não |
| Stills pré-HF-004.1 | `archives/hyperframes-hf004/pre-hf004-1-stills/` | — | 180 KB | Antes da correção de oclusão | Histórico | Não | Não | Não |
| Logs da rodada (185 arquivos) | `logs/hf004/` | — | 5,1 MB | `check-*`, `keyframes-*`, e2e, smokes, guias | Sim | Não | Parcial | **Sim** (conjunto) |
| Empacotador da rodada | `tmp/hf004/package_hf004_1.py` | — | ~30 KB | Script que constrói e verifica o ZIP (gates de CRC, hashes, 15 itens, ffprobe) | Sim | Não | — | **Sim** |
| `tmp/hf004` inteiro | `tmp/hf004/` | — | ~1,1 GB | Caches, staging, renders, extrações, perfis | Não | Não | Maior parte reprodutível | Não (selecionar) |

**Regra:** não adicionar binários grandes ao Git por conveniência; não copiar arquivos para
fora da raiz; não enviar artefatos a serviços externos. Se outro computador precisa de um
arquivo que só existe em `.workspace/`, a escolha é (a) transferir o arquivo explicitamente
pelo meio que o titular autorizar, ou (b) promover o arquivo para o diretório versionado
correcto e commitá-lo. Não existe terceira opção silenciosa.

## K. Handoff de agentes e worktrees

| Worktree | Branch | HEAD | Estado |
|---|---|---|---|
| checkout principal | `main` | `7f1c7ff` | **Tem trabalho de outra linha não commitado**: `M tools/render_local.py`, pastas `02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v2/`, quatro arquivos em `04-legendas/` (NS-001 v2 Studio Bella), `.qoder/`, `skills-lock.json`. **Preservar**; nada disso foi tocado nesta rodada e nada foi incluído em commit documental. |
| `.workspace/worktrees/hf001` | `codex/hyperframes-core-migration` | `75f8ca9` | intacta |
| `.workspace/worktrees/hf004` | `codex/hyperframes-creative-hf004` | `c1bcc54` ou posterior | usada por esta entrega |
| `.workspace/worktrees/ns001v2` | `feat/ns001-studio-bella-v2` | `1efecbb` | intacta |
| `.workspace/worktrees/op24` | `codex/operacao-resultado-24` | `2bb1414` | intacta |
| `.workspace/worktrees/op26` | `codex/operacao-resultado-26` | `3cf2fdc` | intacta |

Nenhuma worktree foi criada, movida ou removida nesta rodada; `git worktree list` acima é o
estado real. Duas sessões anteriores deixaram processos `python.exe` ativos nesta máquina
(PIDs 6140 e 23472, ~17 MB cada); **não foram encerrados** por não haver prova de que sejam
desta sessão. Servidores do Studio de outras sessões também foram preservados.

## L. Comando de retomada

Prompt pronto em [PROMPT-RETOMADA-HF004.md](PROMPT-RETOMADA-HF004.md). Versão mínima:

> Trabalhe na branch `codex/hyperframes-creative-hf004` (remoto já em dia com
> `c1bcc54`, que traz os commits documentais da HF-004.2 sobre a base técnica `296c130`). Leia
> `docs/contexto/CONTINUIDADE-HF004-OUTRA-IDE.md` e depois
> `docs/hyperframes-criativo/REVISAO-INDEPENDENTE-PENDENCIAS.md`. Escopo inicial: revisar a
> versão exata do Reel e dos cinco PNGs e reproduzir/refutar RIP-01 em sandbox. **Sem merge,
> sem deploy, sem publicação, sem nova implementação de código além do que for autorizado.**
> Os artefatos de `.workspace/` listados na seção J podem não existir nesta estação e exigem
> transferência separada.

## Checklist de encerramento desta estação (FASE 14)

| # | Item | Estado |
|---|---|---|
| 1 | Estado real do Git conferido (branch, HEAD local/remoto, upstream, ancestrais) | ✅ |
| 2 | Worktrees e checkout principal inventariados, sem alteração | ✅ |
| 3 | Documentação versionada auditada e reconciliada com os resultados executados | ✅ |
| 4 | Linha do tempo HF-001 → HF-004.2 consolidada | ✅ [CRONOLOGIA-OPERACOES.md](../migracao-hyperframes/CRONOLOGIA-OPERACOES.md) |
| 5 | Três achados da revisão independente registrados com linhas conferidas | ✅ [REVISAO-INDEPENDENTE-PENDENCIAS.md](../hyperframes-criativo/REVISAO-INDEPENDENTE-PENDENCIAS.md) |
| 6 | Nenhum achado corrigido ou reproduzido nesta IDE | ✅ (conforme instrução) |
| 7 | Pendências humanas, de licença, de CI e de integração registradas | ✅ §G |
| 8 | Artefatos locais inventariados com hash e tamanho recomputados | ✅ §J |
| 9 | Documento mestre de continuidade criado | ✅ este arquivo |
| 10 | Prompt de retomada criado | ✅ [PROMPT-RETOMADA-HF004.md](PROMPT-RETOMADA-HF004.md) |
| 11 | Índices atualizados (`docs/README.md`, `docs/contexto/README.md`, `docs/governanca/MAPA-DOCUMENTAL.md`, `docs/migracao-hyperframes/README.md`, `docs/hyperframes-criativo/README.md`) | ✅ |
| 12 | Links relativos conferidos e caminhos citados existentes | ✅ |
| 13 | Nenhum segredo, credencial ou configuração de dispositivo em arquivo versionado | ✅ |
| 14 | Commits documentais seletivos, sem `git add .`, sem MP4/ZIP/cache | ✅ (nestes commits) |
| 15 | Push normal (sem force) para a branch autorizada e SHA remoto conferido | ✅ push inicial `296c130..c1bcc54` e os commits documentais de fechamento subsequentes; em cada envio o HEAD local igualou o remoto e a árvore ficou limpa |
| 16 | Árvore de trabalho limpa após os commits | ✅ |
| 17 | `main`, demais branches e demais worktrees intocadas | ✅ |
| 18 | Nada publicado, agendado, implantado ou mesclado | ✅ |

Liberação comercial continua **bloqueada** pela aprovação humana da versão exata; este
checklist encerra a **estação de trabalho**, não a campanha.
## HF-005 — continuação do hardening (28/11/2026)

A continuação imediata não é mais a HF-004.2: é a **HF-005** na branch
`codex/hyperframes-hardening-hf005`, worktree `<RAIZ>/.workspace/worktrees/hf005`,
base `845b7b5`. O relatório canônico, com achados RIP-01/RIP-02/RIP-03, ACH-01, risco
residual, itens abertos e handoff, está em
[../hyperframes-criativo/HF-005-RELATORIO-HARDENING.md](../hyperframes-criativo/HF-005-RELATORIO-HARDENING.md).

O checklist histórico desta página (seções A–L) descreve a estação HF-004.2 e permanece
válido como registro; ele **não** autoriza merge, publicação ou deploy da HF-005. Os itens
P0 atuais são HF005-R1/R2 (regressão e prova de rede em ambiente sem restrição), HF005-R3
(push/credencial) e HF005-R4 (aprovações humanas).
