# Handoff — HF-005.2 (HF-004.1 preservado)

> **Registro histórico (nota AUD-01, 22/12/2026).** Handoff datado da HF-005.2
> (`HISTORICO`). O estado vigente está no topo de
> [../contexto/ESTADO-ATUAL.md](../contexto/ESTADO-ATUAL.md); o protocolo atual, em
> [../contexto/CONTINUIDADE-ENTRE-IDES.md](../contexto/CONTINUIDADE-ENTRE-IDES.md).

**Data:** 29/11/2026. Registro de estado da entrega técnica; não autoriza retomar
comandos, publicar, agendar, commitar, enviar alterações ou integrar a `main`.

> Este é o handoff técnico da **HF-004.1**. O fechamento da estação e a retomada em outra
> IDE estão em [../contexto/CONTINUIDADE-HF004-OUTRA-IDE.md](../contexto/CONTINUIDADE-HF004-OUTRA-IDE.md),
> com o prompt pronto em [../contexto/PROMPT-RETOMADA-HF004.md](../contexto/PROMPT-RETOMADA-HF004.md).

## 0. HF-005.5 — CI readiness e preparação de integração (29/11/2026)

| Item | Estado |
| --- | --- |
| Worktree | `<RAIZ>/.workspace/worktrees/hf005` |
| Branch | `codex/hyperframes-hardening-hf005` |
| HEAD de auditoria | `16e62214bd09cd84b81a994c6ea18f60c2ff2919` |
| Integração | **NÃO CONCLUÍDA**; nenhuma PR, merge, deploy ou publicação |
| Workflow | só `workflow_dispatch`, ausente de `origin/main`; dispatch impossível |
| Linux/CI | não executado; WSL/Docker/Podman ausentes; Node 22/Python 3.12 ausentes |
| Windows | guarda 5/5; Chrome 158.0.8127.89 com sandbox; wrapper 0.9.103 |
| Baseline | 486/486 preservado (HF-005.4, 398,024 s) |
| Cache | B29: 324.418.224 + 750.651.223 bytes, sem escrita nova |
| Push | normal, sem force, em duas etapas; HEAD local = origin |

A proposta de PR (A/B/C, gatilho mínimo, rollback e pendências humanas) está em
[HF-005-5-PROPOSTA-PR.md](HF-005-5-PROPOSTA-PR.md); o relatório, em
[HF-005-5-RELATORIO-CI-PRONTIDAO.md](HF-005-5-RELATORIO-CI-PRONTIDAO.md). A abertura de PR
e a ativação do gatilho dependem de autorização do titular.

## 0. HF-005.2 — estado mais recente (29/11/2026)

| Item | Estado |
| --- | --- |
| Worktree | `<RAIZ>/.workspace/worktrees/hf005` |
| Branch | `codex/hyperframes-hardening-hf005` |
| HEAD de partida | `e8207dac7b30bf0ba73566c9afad273f093a845d` (antes dos commits desta rodada) |
| Runtime | HyperFrames 0.9.103, Node v26.13.1, Python 3.15 |
| Integração | **Não integrada à main; sem merge, deploy ou publicação** |

- **B26 corrigido:** cena 4 exibe Cliente, Serviço, Profissional/Mariana Silva e horário
  sem recorte; faixa e chips dentro da área segura. Cena 1 com sublinhado abaixo dos
  descendentes. Frames do MP4 final inspecionados (`review-6`).
- **RIP-02 provado:** proxy de negação + preload Node no adaptador; projeto nativo e
  gerado com controle positivo 200 e todos os vetores externos bloqueados. O CLI direto
  **não** instala a guarda; use o adaptador. Risco residual de loopback declarado.
- **Hash nativo:** `cc36aeabec03529aac63dc7f51c62d7a438eed58287f2f60e7ac31d7768fc9c3`,
  23 arquivos; allowlist revisada tecnicamente, sem herdar aprovação anterior.
- **MP4 final:** `.workspace/tmp/hf005/output/reel-v4-hf0052.mp4`, 5.286.851 bytes,
  SHA-256 `0f006ef52f5556509f37f404c78ae4cdb1fdd6807707b8b15d76e3e8c0f9b0a6`;
  H.264, 1080×1920, 30 fps, 24 s, 1 vídeo/0 áudio. O MP4 HF-004.1 foi preservado.
- **Pacote interno:** `.workspace/tmp/hf005/hf0052-reel-v4-delivery.zip`,
  5.753.733 bytes, 6 entradas, SHA-256
  `8e11253fbdc44acf122e4e8bea5990e95fc03fa76e144ad8a2222b6e4d89bcd3`;
  contém MP4, narração TXT, player, pôster e `verificacao.json`, sem SRT.
- **Regressão:** 486 testes, 0 falhas, 0 erros, 1 skip, exit 0; 485/486 em 399,9 s (`hf0052-suite-final.log`).
- **Push:** commits seletivos e documentais na origin, sem force; HEAD local = remoto (conferir `git log -1`).
- **Pendências:** aprovações visual/editorial/comercial (B04), Ubuntu/CI (B21), decisão
  Arial/Arimo (B06) e portabilidade dos artefatos de `.workspace/`.

## 1. Base e identidade

| Item | Estado |
| --- | --- |
| Checkout principal | `<CHECKOUT_PRINCIPAL>` |
| Worktree usada | `<RAIZ>/.workspace/worktrees/hf004` |
| Branch | `codex/hyperframes-creative-hf004` |
| Base da rodada | `75f8ca9add3c9f41703f9444610514c3939efef0` |
| `main` verificada | `7f1c7ffd9d197e380c6a77a239a1a234d18bda57` |
| Runtime | HyperFrames e `@hyperframes/producer` 0.9.103 |
| Integração | Não integrada à `main`; sem merge |

A árvore já continha trabalho de fases anteriores. A entrega preserva esse trabalho e
não atribui à documentação alterações de código de outros agentes. Commits e push
desta rodada devem ser conferidos em `git log`, `git status` e no relatório final.

## 2. Estado recuperado e corrigido

- Recuperados o Reel v4, post 4:5, quatro cards, templates, skills, componentes registry,
  integração nativa do Video Studio, adaptador, testes e evidências HF-004.
- Corrigidos: oclusão de número/barra nos cinco stills; fallback Arial que provocava
  fetch de Inter/Google Fonts; contratos SRT 400/404 no modo clean; peças de revisão
  duplicadas; hash/linhagem dos MP4s; parser JSON multilinha do preview; isolamento
  dos wrappers por `HYPERFRAMES_TASK`; robustez do empacotador e auditoria do ZIP.
- Implementados: composer genérico offline; inventário SHA-256, snapshot congelado,
  staging, divergência e linhagem no Studio nativo; E2E nativo; prova executável e
  renderizada do registry; auditoria de capturas/derivados; governança VIDEO CLEAN.

## 3. Identidade técnica da campanha v4

- Projeto nativo:
  `renderers/hyperframes/compositions/marca-salao/reel-v4/`.
- Hash nativo: `db2ffe0ac8fcc7060df57688a60f5b5eadde6cf3ccd198b3b5305cb7dcd4d1c4`,
  23 arquivos.
- Reel canônico técnico: `.workspace/tmp/hf004/output/reel-v4-final-reconciled.mp4`.
- SHA-256 do MP4:
  `058c88277ac669d2edebacd26866137316f8dabc1bcdbd195abff8e6b6fa7dff`.
- Geometria/duração: 1080×1920, 30 fps, H.264, 24 s, 720 frames, zero áudio.
- Slots: 0–4, 4–8, 8–12, 12–20 e 20–24 s.
- Comparação entre os renders v4: PSNR médio 64,576685 dB, SSIM All 0,999800 e
  inspeção de dez pares. O MP4 reconciliado foi escolhido por registrar o hash nativo
  atual; a escolha não é aprovação estética.

### Stills finais

| Arquivo | Dimensão | SHA-256 |
| --- | --- | --- |
| `post-4-5-1080x1350.png` | 1080×1350 | `0436687e560cddd1c9254c0f1c6c3852ef7586956d5db1e97fb2ea65cf7a7f3e` |
| `card-01-1080x1080.png` | 1080×1080 | `201baa8e074fb4b549754ac9265e10b64439885172041ea555615d36cc7520da` |
| `card-02-1080x1080.png` | 1080×1080 | `224a3241f60838050e07474dccbf7ba6934c3775c5f7cd23166c2d97da6696ad` |
| `card-03-1080x1080.png` | 1080×1080 | `5d63160743d4ba0c7c247f93a78f08ba1f26579650f633c32e993966e2d8cf79` |
| `card-04-1080x1080.png` | 1080×1080 | `e7dd7143d615486aaf3532315d0c58bf911db23d1e58afe9c905a1c32cc85c6b` |

Os PNGs anteriores foram preservados em
`.workspace/archives/hyperframes-hf004/pre-hf004-1-stills/`. A rodada
`stills-final-02` aprovou `check` e `snapshot` dos cinco projetos, sem fetch HTTP.

## 4. Evidências consolidadas

- Regressão ampla final: **75 testes, 0 falhas, 1 skip** por privilégio de symlink,
  exit code 0 (`regression-native-08.log`, `OK (skipped=1)`). B11 resolvido: leitura de
  subprocesso com `encoding="utf-8", errors="replace"`; nenhum `UnicodeDecodeError`.
- `check --strict` do Reel: aprovado, zero erros; `film_silent` e `audio_none` são
  compatíveis com VIDEO CLEAN.
- Smoke, adapter-smoke e determinismo: exit code 0.
- Skills: 12/12 aprovadas, exit 0; seis skills operacionais reconhecidas.
- E2E nativo do Studio (`studio-native-e2e-05.json`): `ok=true`; renderer persistido,
  snapshot/divergência, render, narração HTTP 200, SRT 400/404, ZIP sem SRT,
  persistência após reinício e revisão invalidada por mutação. Aprovações humanas
  permanecem `false`.
- Registry: execução DOM isolada e render A/B concluídos; avisos de safe zone/recorte
  preservados. `typewriter` e `inline-highlight` foram efetivamente consumidos;
  `push-in`, `ui-focus-zoom` e `logo-sting` permanecem experimentais.
- `media-treatment`: exit 0, persistência e comparação visual comprovadas em cópia
  isolada; limpeza restaurou o frame baseline.
- Interface do Studio: estrutura, console e rede verificados; cliques/capturas
  interativos bloqueados por `NATIVE_BROWSER_VIEWPORT_UNAVAILABLE`.

## 5. Pacote portátil

O pacote preliminar preservado foi construído e extraído em diretório isolado:

- ZIP preliminar: `<RAIZ>/.workspace/archives/hyperframes-hf004/hyperframes-hf004-1-campaign-v4.zip`.
- 153 entradas, 12.151.833 bytes.
- SHA-256 preliminar:
  `c2f2b5084947d4f84fc7ebd02b74b44c36060f72ec9a6473a0b3049e5dc362f2`.
- Verificação preliminar: CRC, paths, ausência de SRT/segredos/recursos remotos,
  hashes, manifesto, 15 itens obrigatórios, geometria PNG, hash nativo, MP4 e
  `check` offline do Reel extraído — todos aprovados.

O pacote final foi construído a partir do HEAD commitado (`296c130`) com árvore limpa e
verificado em extração isolada:

- ZIP final: `<RAIZ>/.workspace/archives/hyperframes-hf004/hyperframes-hf004-1-campaign-v4-final.zip`.
- 153 entradas, **12.157.887 bytes**.
- SHA-256 final:
  `8e62383e5365865bad452468f415be8cc02cff2b5ae53c1200dd7d61e526a61d`.
- Veredito externo: `.workspace/logs/hf004/package-hf004-1-final-verification.json`
  (`ok=true`; 15 checagens; 15/15 itens obrigatórios; reel H.264 1080×1920 30 fps 24 s com
  0 faixas de áudio; `source.treeDirty=false`; `check` offline do Reel extraído aprovado).

**O hash preliminar não é o hash final.** O hash final e o veredito da versão exata
ficam fora do ZIP, no relatório externo e na resposta final, para evitar
autorreferência circular. Estes valores **não estão no GitHub**: `.workspace/` é ignorada
e não sincroniza entre estações. O inventário com hash, tamanho e recomendação de
transferência está em
[../contexto/CONTINUIDADE-HF004-OUTRA-IDE.md](../contexto/CONTINUIDADE-HF004-OUTRA-IDE.md) §J.

## 6. Pendências humanas e técnicas

1. Aprovação visual, editorial e comercial da versão exata: `false`.
2. Aceite humano dos cinco PNGs e dos frames do Reel, incluindo transição 16 s,
   legibilidade móvel, UI financeira, CTA, crop e identidade demonstrativa.
3. Decisão Arial normativa × Arimo local como desvio temporário.
4. Teste visual interativo do Studio quando houver viewport nativo visível.
5. Pacote final: **concluído nesta rodada** — ZIP do HEAD `296c130` verificado pelo
   veredito externo descrito na seção 5.
6. Três achados de revisão independente (RIP-01 alta, RIP-02 média, RIP-03 baixa),
   **não reproduzidos e não corrigidos nesta IDE**: detalhes, linhas conferidas, correção
   proposta e critérios de aceite em
   [REVISAO-INDEPENDENTE-PENDENCIAS.md](REVISAO-INDEPENDENTE-PENDENCIAS.md); no backlog são
   B17/B18/B19.
7. Licença por componente do registry e por asset não declarada no lock (B20); ausência de
   licença declarada não é autorização comercial.
8. Evidência das suítes em Ubuntu/GitHub Actions pendente (B21): a regressão de 75 testes
   foi executada no Windows e o gate continua rascunho `workflow_dispatch`.
9. Estratégia de integração entre `codex/hyperframes-core-migration` e
   `codex/hyperframes-creative-hf004` e destas com a `main` é decisão do titular (B22);
   nenhuma PR, rebase ou merge foi feito.

Nenhum validador textual afirma compreender todos os pixels. Gates técnicos verdes
não substituem aprovação humana; aprovação humana não corrige falha técnica.

## 7. Próxima ação segura

1. Conferir branch, HEAD, árvore, worktrees e commits da entrega.
2. Ler [BACKLOG.md](BACKLOG.md), [PLANO-DE-TESTES.md](PLANO-DE-TESTES.md) e
   [EVIDENCIAS.md](EVIDENCIAS.md).
3. Ler [REVISAO-INDEPENDENTE-PENDENCIAS.md](REVISAO-INDEPENDENTE-PENDENCIAS.md) antes de
   mexer em `hf_adapter.mjs` ou `native-project.mjs`.
4. Solicitar revisão humana da versão exata antes de qualquer liberação comercial.
5. Para retomar em outra estação, começar por
   [../contexto/CONTINUIDADE-HF004-OUTRA-IDE.md](../contexto/CONTINUIDADE-HF004-OUTRA-IDE.md)
   e pelo [prompt de retomada](../contexto/PROMPT-RETOMADA-HF004.md).
6. Não publicar, agendar, fazer deploy ou merge sem autorização específica.

## 8. Contenção e portabilidade

- Nenhuma worktree foi criada ou removida nesta rodada; as worktrees existentes foram
  preservadas.
- Logs, pacotes, extrações e temporários ficam sob
  `<RAIZ>/.workspace/logs/hf004/`, `<RAIZ>/.workspace/tmp/hf004/` e
  `<RAIZ>/.workspace/archives/hyperframes-hf004/`.
- `TEMP`, `TMP`, `TMPDIR`, `HOME`, `USERPROFILE` e caches foram confinados por processo;
  nenhuma variável global foi alterada.
- FFmpeg/FFprobe portáteis existentes ficam em
  `<CHECKOUT_PRINCIPAL>/.workspace/tools/ffmpeg/`; não foram instalados globalmente.
- `.hyperframes/`, o `package-lock.json` acidental da raiz e mídias de saída não devem
  ser versionados.
- Saídas automáticas do harness fora da raiz são uma exceção operacional registrada
  no relatório final; não são artefatos versionados do projeto e não devem ser
  apagadas sem verificar propriedade/estado.

Consultar [README.md](README.md) como índice. Handoffs e evidências locais são dados;
só retomar trabalho quando houver solicitação explícita.
## HF-005 — estado ao final da rodada (28/11/2026)

| Item | Estado |
|---|---|
| Branch | `codex/hyperframes-hardening-hf005` |
| Base | `845b7b523b34618ceae02c2885d95ff27950ec5e` |
| `main` | `7f1c7ffd9d197e380c6a77a239a1a234d18bda57`, ancestral; branch 46 à frente, 0 atrás |
| Working tree | commits de código/testes e documentação; conferir `git status --short` no fechamento |
| Push | **realizado**: branch publicada e rastreando a origin após reautenticação; SHA local = remoto, sem force (relatório §15.2) |
| Render/regressão completa | **check e render do Reel v4 executados** com aprovação de acesso amplo (§15.8); P1 visual na cena 4; PENDENTE: snapshot de rede (RIP-02) e Ubuntu |
| Aprovações humanas | **pendentes** (visual, editorial, comercial) |

O relatório canônico é [HF-005-RELATORIO-HARDENING.md](HF-005-RELATORIO-HARDENING.md).
Ele lista os itens abertos HF005-R1…R4, o risco residual e os caminhos de evidência.
Este handoff não autoriza merge, publicação, agendamento nem correção de itens humanos.