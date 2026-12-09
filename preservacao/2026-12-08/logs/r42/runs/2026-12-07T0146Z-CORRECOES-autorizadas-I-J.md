# Run 2026-12-07T0146Z — passe de correções autorizadas (erratas da Fase I + teste do agregado + projeção content×raw + R-1)

- Sessão (hook): `6dc80e5d-2e38-8666-bdf1-fe3a54abf888` · runId `ba87d536-8453-428a-9815-accd71d8b15a`
- **Não é item da fila.** Nenhum `taskflow_start`/`taskflow_claim` foi feito; `attemptId` não existe
  por construção. A fila segue com o driver horário como executor principal: T-041…T-050
  `completed`, **T-051 (Fase K) `pending`**, 12 `pending` no plano inteiro.
- Trava: adquirida por **criação exclusiva** (`wx`) às 01:46:38.897Z, depois de a Fase J ter
  liberado a sua às 01:44:57.326Z (confirmado por esta sessão às 01:45:12.759Z via monitor
  `b89udtkt4` e por `git status` às 01:45:28Z). Heartbeat renovado às 01:52Z e 01:58Z, sempre
  relendo o `runId` antes de gravar. Liberação ao final, condicional ao `runId`, com `existsSync`
  conferido depois.
- Base: worktree `.workspace/worktrees/r42`, branch `feat/r42-presets-comerciais`, HEAD inicial
  `17e04f9` (ponta da Fase J, já em `origin`). O checkout principal não foi tocado.

## O que o titular autorizou (mensagem de 06/12) e onde cada item caiu

| Autorização | Execução |
| --- | --- |
| Verificação efetiva da liberação do RUN.lock, com registro fiel | `runs/2026-12-07T0127Z-verificacao-liberacao-lock-T-049.md`, agora com o fechamento das 01:45Z (liberação real da Fase J às 01:44:57.326Z, observada independemente às 01:45:12.759Z) e o achado de disciplina do heartbeat (intervalo de 22 min 21 s dentro da Fase J, acima do teto de 10 min do contrato) |
| Correção das duas erratas documentais da Fase I | `docs/planejamento/R42-FASE-I.md` §7, com marcação `[Emenda de 07/12/2026]` no lugar do texto falso; §10 registra a emenda por extenso |
| Teste negativo específico para `MEDIA_SET_MISMATCH` "nas fases pertinentes" | `platform/tests/preset-integrity.test.ts`: `I.2: o agregado de midias e reconferido mesmo quando o documento e re-assinado` |
| Tratamento de R-1 e da projeção content×raw durante a integração | projeção: `verifyPresetInstanceManifest` passou a autorizar **somente** `contentSha256` (com teste); R-1: §12 de `docs/planejamento/R42-FASE-J.md`, que é a pendência imediata do catálogo para a Fase K |

## Errata 1 — contagem de códigos (fato medido)

`PresetIntegrityFailureCode` tem **18** códigos; `PresetIntegrityUnverifiedCode` tem **5**. O
registro da Fase I escreveu "Dos 23 códigos de `PresetIntegrityFailureCode`", somando as duas
listas. A correção declara as duas contagens separadamente em vez de trocar um número por outro.

## Errata 2 — a projeção do digest era alcançável

`integrityTextOf` é privado (`platform/src/preset-integrity.ts:504`), mas a projeção é
reconstruível com primitivos exportados: `sha256Hex(canonicalJsonText(corpoSemWork))` dá o
`integrityDigest` e `sha256Hex(canonicalJsonText({...corpo, work, integrityDigest}))` dá o
`documentSha256`. Logo o ramo do agregado de mídia não é "defesa contra chamador hipotético": é o
comportamento esperado de qualquer fluxo que chame a camada — e ele não tinha caso.

## Teste novo (27º) e por que ele é negativo de verdade

Adultera `media[0].sha256`, mantém `mediaSetSha256` antigo e re-assina os dois digests. As
asserções separam os passos: o agregado registrado difere do recomputado (`mediaSetCanonicalSha256`)
e a conferência reprova em `PRESET_INTEGRITY_MEDIA_SET_MISMATCH` com `subject = mediaSetSha256`.
Se a re-assinatura estivesse errada, o código alcançado seria `DIGEST_MISMATCH` — o teste falharia
por motivo visível, não por falso positivo. Controle positivo na mesma suíte: o manifesto íntegro
aprova e declara `media-set` em `checked`.

## Projeção content×raw — restrição, não relaxamento

Antes: `listed || rawListed` → `allowlisted`. Agora: só `listed` (conteúdo) autoriza; quando o cru
coincide e o de conteúdo não, a recusa traz mensagem própria explicando que o gate recalcula a
projeção de conteúdo. Motivo: o gate de produção (`renderers/hyperframes/adapter/hf_adapter.mjs:359`
sobre `native-project.mjs:212`) **nunca** consulta o raw; aceitar raw nesta camada diria ao
operador "projeto aprovado" num caso em que o render seria bloqueado — falsa segurança, vedada pela
§13. Verificações de portabilidade:

- Nenhuma das 5 entradas da allowlist é "cru apenas": as de projeto com pin de linha têm
  `raw == content`, e `reel-v4` tem `cc36aeab` (conteúdo do checkout) e `cd733af0` (conteúdo
  commitado), ambas projeções de conteúdo.
- `I.3: projetos antigos sem pin de linha ainda caem na allowlist pela projecao de conteudo`
  continua verde; `I.4: manifesto do registro real confere contra a arvore real e a allowlist`
  continua bloqueando a preset real (`c1efc9a4…` **fora** da allowlist — decisão do titular, não
  desta camada).
- `git diff -- tenants/` **vazio**; `.gitattributes` intocado.

## R-1 registrado para a Fase K (sem decidir por conta própria)

Fato medido: o host `index.html` de `pc-saas-product-showcase` tem **0**
`data-composition-variables`; as 28 declarações estão uma por subcomposição (5 arquivos). A
Fase H agrega declarações globalmente, por isso aprova — a verificação é de existência, não de
âmbito. A documentação do motor põe o override por instância de subcomposição em
`data-variable-values` **do host**, o que reescreve `index.html` e muda o hash; e a cascata
`--variables-file` raiz → subcomposição **não é documentada**. A Fase K não pode, portanto,
declarar a parametrização concluída sem prova de render; os dois caminhos legítimos (composição
derivada autorizada ou revisão do template com declarações no host) mexem em identidade de projeto
e são decisão do titular. Escrito em `docs/planejamento/R42-FASE-J.md` §12, que é para onde a
fila olha ao entrar em K.

## Gates

| Gate | Comando | Resultado |
| --- | --- | --- |
| Tipos | `npm run typecheck` | limpo, exit 0 |
| Camada de integridade | `node --test dist/tests/preset-integrity.test.js` | **27/27**, 0 falhas |
| Suíte completa | `npm test` | **1138 testes / 1131 passaram / 0 falhas / 7 pulados**, exit 0 (Fase J: 1137/1130/0/7) — TAP em `logs/r42/runs/npm-test-correcoes-0712.txt` |
| Catálogo | `npm run --silent content:presets` | exit 0 — 1 preset, 9 aspectos |
| Contrato | `npm run --silent content:validate-preset -- --preset ../presets/pc-saas-product-showcase/1.0.0.json --instance examples/presets/pc-saas-product-showcase.c001.instance.json` | exit 0, mesmos avisos de camada das Fases G/H/I/J |
| Guardrails | `git diff -- tenants/` | vazio |
| Glifos | varredura CJK/cirílico nos 4 arquivos tocados | limpa |
| Python | `pytest` | não executado: ausente nesta estação (limitação já declarada em G/I/J) |

## Commits e estado final

- `882eb0d` — `fix(presets): corrige as erratas da fase I e restringe a allowlist ao conteudo`
  (4 arquivos: 2 docs versionados, 1 módulo, 1 suíte; +183/−10). Push normal
  `17e04f9..882eb0d` em `origin/feat/r42-presets-comerciais`; sem PR, sem merge, sem force.
- Worktree ao final: limpa, em dia com `origin`. Nenhum servidor ou Chrome iniciado por esta
  execução; nenhum arquivo de testeresidual — os fixtures vivem em `platform/dist/.preset-*-tmp-*` e os
  testes os removem.
- Evidência local de estação (não versionada): este log, `npm-test-correcoes-0712.txt`,
  `logs/r42/fases/I.md` (correção acrescentada) e `tmp/r42/correcoes/coverage_probe.mjs`.
- Próximo candidato da fila: **T-051 — R4.2 Fase K: integração com o Video Studio** (dependência
  T-050 satisfeita), que pertence ao driver horário.
