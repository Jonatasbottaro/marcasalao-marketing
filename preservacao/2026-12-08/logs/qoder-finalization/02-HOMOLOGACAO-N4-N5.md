# 02 — Homologação técnica de N.4 e N.5 + ficha do titular

QODER-06, etapas H (N.5) e I (N.4). Escopo: **validar tecnicamente** N.4/N.5 (§4).
Validação técnica não equivale a aprovação humana quando esta é exigida (§4).

Árvore auditada: `feat/r42-presets-comerciais` = `1b2cdbef314bd4ec1b4a3ef93ff1e293a2f6a95d`
(checkout em `.workspace/worktrees/r42`, idêntico à remota, 0/0). `git status` na worktree depois da
auditoria: exatamente as 4 alterações preexistentes (`M platform/src/preset-media-verify.ts`,
`M platform/tests/preset-media-verify.test.ts`, `?? tools/ci_studio_preset_flow_ui_proof.py`,
`?? tools/ci_studio_preset_negative_proof.py`). **Nada foi escrito, commitado ou apagado ali.**

## 1. N.5 — parecer técnico: **parcial, com numeração a corrigir**

Escopo original medido em `docs/planejamento/R42-FASE-N.md:24` (T-065) e
`R42-MISSAO-presets-comerciais.md:1431-1444`: **dez** cenários negativos literais, critério de aceite
":1446 — 'A validação deve impedir geração ou execução insegura'". `R42-FASE-N.md:155` diz, ainda,
"N.4 e N.5 não foram executados aqui" — o documento da fase **não** cobre a execução.

**Correção factual à numeração reportada.** "29 casos / 27 recusas" é aritmeticamente reproduzível,
mas está **rotulado errado** [medido no harness]:

| grandeza | valor real | fonte |
| --- | --- | --- |
| cenários negativos da missão | 10 | `tools/ci_studio_preset_negative_proof.py:62-66` |
| linhas produzidas | 29 = 1 controle + 21 rota/CLI + 6 camada física + 1 integridade | `:374-377`, `:382-523`, `:551-556`, `:561` |
| sondagens negativas | 28 | 29 − 1 linha de controle |
| recusas negativas reais | **26** | — |
| aceitações | 2 (controle + coerente) | — |
| "recusas" reportadas | 27 | `:583` conta a linha de controle, porque `:377` faz `refused = ctrl['valid'] is True` |

Ou seja: a linha de controle — que **deve** ser aceita — entra na conta de recusas. Reportar 27 recusas
nega o próprio sentido do controle. Números corretos: **29 linhas · 28 sondagens · 26 recusas ·
10 cenários**. Detalhe adicional: `:584` chama de `aceitos` o comprimento de `lacunas`, então o campo
do JSON não conta aceitações — conta brechas. Isso precisa ser renomeado antes de virar contrato.

**As "duas lacunas" não eram desconhecidas.** Elas estão nomeadas no próprio código:
`LACUNA-DE-ROTA` em `:441` e `:483` (cenário 5 "arquivo inválido" na rota HTTP e na CLI). §12 pedia
identificá-las; identificadas, com linha.

**Cobertura por código de erro — 13/13.** A união de `platform/src/preset-media-verify.ts:35-48`
tem 13 códigos; cada um é lançado em um ponto e exercitado por um dos 11 `test(` de
`platform/tests/preset-media-verify.test.ts` (158, 176, 188, 199, 219, 229, 249, 259, 273, 286, 297).
Execução desta auditoria: `# tests 11 / pass 11 / fail 0 / skipped 0` [medido].

`PRESET_MEDIA_SUBTYPE_MISMATCH` existe: união `:42`, tabela png/jpeg/webp `:119-124`, lançamento
`:293-295`, teste `preset-media-verify.test.ts:199-217` com três disfarcamentos e controle coerente.
**Mas só na árvore de trabalho não commitada** — o `git diff` mostra +11 linhas ainda sem commit.

Ressalvas medidas: (a) `PATH_ESCAPE` tem ramo de `EPERM` no teste `:244-246` que conta como passe sem
exercitar o código; (b) o harness e os 2 arquivos modificados **não estão versionados** e não há
referência a `ci_studio_preset` em `.github/workflows/` — em outra estação, N.5 não existe.

**Lacuna estrutural (a mais grave).** `verifyPresetMediaFiles` **não tem chamado de produção**: as
únicas ocorrências do símbolo são o próprio módulo e o harness `ci_studio_preset_negative_proof.py`
(inclusive o JS inline que ele gera, `:238`, `:248`, `:555`). A camada física que recusa o cenário 5 é,
hoje, código morto no fluxo real. Isso significa que o cenário "arquivo inválido" só é recusado por
uma autoridade que a produção nunca consulta — e é por isso que as duas lacunas persistem.
Candidato a achado novo **Q06-F03** (P1).

Pendências objetivas de N.5: versionar os 3 arquivos; arquivar o stdout da matriz (a linha `LINHAS`
de `:579` nunca foi salva em lugar algum — a contagem 29/27 só existe em prosa) e o `npm test` cru da
rodada; corrigir a nomenclatura de contagem; **decisão de escopo do titular**: plugar ou não a camada
física no fluxo de produção. Sem essa decisão, N.5 não fecha.

## 2. N.4 — parecer técnico: **não homologável como está**

Escopo medido em `R42-MISSAO-presets-comerciais.md:1409-1427`: 11 passos literais (Abrir Studio → … →
**Exportar** → Conferir arquivos), registrar todas as intervenções, e o fluxo da segunda campanha **não
deve** depender de requisições HTTP manuais, scripts personalizados ou edição de arquivos internos.
Critérios do backlog: navegador real, captura por etapa, registro de console, **ausência de
`pageerror`**, exportação projetada pela fila, lista de intervenções.

O que a corrida de 2026-12-07T22:12Z de fato produziu [medido]:

- evidência de navegador real: `n4-navegador.json` com 43 passos, 56 chamadas, 4 intervenções;
  14 PNGs `runs/shots/n4-01..14-*.png`; `n4-run-stdout.log` com 17 notas `[passo N]`;
  `n4-fast-suite.json.log` com 555/0/0/3, 36 módulos, 358,8 s.
- 14 logs de console de tentativa de porta (`console-n4-8821..8835.log`); **só a 8835 passou**.

Quatro pontos que impedem a homologação técnica, todos com linha:

1. **Um dos 11 passos não foi executado.** `tools/ci_studio_preset_flow_ui_proof.py:427-429` apenas
   assera que **não existe** botão "Exportar agora" — não exporta. O log confirma em prosa
   ("projetada, não executada"). Zero MP4 no disco; a fila ficou `Total: 0`.
2. **A evidência de "reabrir" não é independente.** `n4-11-salvo.png` e `n4-12-reaberto.png` são
   **byte-idênticos** (sha256 `2c583b24c6251e93…`, verificado nesta estação), porque
   `tools/studio/presets.js:732-734` renderiza o mesmo cartão. O passo 9-10 não prova reabertura.
3. **"Zero pageerror" é falso no conjunto.** `console-n4-8832.log:2` registra
   `pageerror: ':has-text(...)' is not a valid selector`. A asserção vale só para a porta 8835, e as
   tentativas anteriores são descritas como "recusões reais da interface".
4. **A prova não é reproduzível como escrita.** O log manda `python tools/... --port 8835`, mas o
   `python` do PATH (`C:\Python315`) não tem `playwright`; só `.workspace/tools/pyvenv` tem. Falta a
   receita no registro. A prova precisa de navegador + servidor local + ffmpeg (5 PNGs sintéticos);
   **não** precisa de rede nem de API paga e **não** renderiza.

Divergência de contagem, adicional: o log alega 5 slots `#preset-slot-*`; o disco confirma **4**
(`midia-abertura` ausente, `:459-461`), enquanto `R42-FASE-N.md:42,82` fala em 5 espaços.

Interpretação em aberto que **não é minha para fechar**: a missão veta "scripts personalizados" e a
prova é um script de 520 linhas. O log resolve isso lendo "motor do fluxo" como *interação humana*,
não como *ausência de automação*. É leitura defensável, mas é interpretação — declaro como
[deduzido], não como conformidade comprovada.

Persistência: o estado em disco do trabalho criado na corrida **não é reconfirmável** —
`.workspace/worktrees/r42/.workspace/studio/works/` está vazio porque o próprio script apaga os
trabalhos no `finally` (`:509-510`) e o projeto criado (`:513`). E 100% da evidência de N.4 mora em
`.workspace/worktrees/r42/.workspace/...`, a árvore duplicada de Q05-F22: some com
`git worktree remove`. Causa raiz reprodutível: `tools/ci_studio_preset_flow_ui_proof.py:33` (ROOT =
worktree) + `:46-48` (RUNS/SHOTS abaixo disso).

## 3. Ficha de validação do titular (etapa I)

Marque V (aprovado), R (rechazado) ou N (não julgo). Assine data/hora UTC por linha.

| # | Item a julgar | Base técnica | O que fica pendente se V |
| --- | --- | --- | --- |
| 1 | Legibilidade, hierarquia e conformidade VIDEO CLEAN das cenas de `n4-10-visualizar.png` | a prova só assera presença de nomes | nada — é julgamento humano |
| 2 | **A-01**: CTA redundante ("Conheça o" / "Conheça o sistema"), `R42-FASE-N.md:114-119` | texto em arte | decisão editorial |
| 3 | **F9**: miniatura indisponível — "não prova reprodução" | log:63-64 | aceitar ou exigir |
| 4 | **Passo Exportar**: autorizar render real (Fase P/§20) para fechar N.4 | nenhum MP4; fila `Total: 0` | §4 proíbe render que dependa de autorização |
| 5 | **F5/F6/F7/F8**: origens incompatíveis, projeto vazio aceito, filtro da fila perdido | log da corrida | corrigir ou aceitar para fechar N.4 |
| 6 | Permitir que `n4-11`/`n4-12` contem como reabertura, sabendo que são byte-idênticos | sha256 igual | exigir nova captura distinta |
| 7 | Aceitar "zero pageerror" restrito à porta 8835 | `console-n4-8832.log:2` | aceitar com ressalva ou reexecutar |
| 8 | **Escopo de N.5**: plugar `verifyPresetMediaFiles` no fluxo de produção | sem chamado de produção | N.5 fica com 2 lacunas permanentes |
| 9 | Allowlist de mídia (`c1efc9a4…` fora de `tenants/marca-salao/guardrails.json`) | pendência herdada | aprovação comercial do preset |
| 10 | Autorizar commit/PR dos 3 arquivos de prova + entrada no CI | hoje fora do CI | sem isso, nada é reproduzível em outra estação |
| 11 | Autorizar realocação da evidência de N.4 para a raiz oficial | Q05-F22 | §10 proíbe remover diretório sem autorização |

Recomendação técnica, sem invadir sua decisão: **N.4 não deve virar `validated` agora** — falta o
passo 10 (Exportar) e a evidência de reabertura é duplicada. **N.5 pode virar `validated` com
ressalva escrita** se você aceitar que a camada física fica fora do fluxo de produção; se não aceitar,
N.5 volta a `running` e a primeira onda muda.
