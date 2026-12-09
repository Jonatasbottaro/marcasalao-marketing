# ETAPA M — 09 · Handoff da QODER-02 para o titular

Sessão `30051992-5fc6-4e1f-918b-e375f352f681` · run `qoder02-fundacao` · 2026-12-07 (UTC 16:51Z–…).
Raiz usada: `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing` (`git rev-parse --show-toplevel`).

## 1. Estado da missão

**GO PARCIAL.** As 15 condições do §18 estão satisfeitas com evidência, mas duas limitações impedem o
GO completo: (a) a independência do TaskFlow foi provada por varredura estática e ambiente sem
variáveis, **não** pelo harness com o MCP indisponível (T09 é SIM); (b) a exclusão mútua vale por
sistema de arquivos local — a ativação fica condicionada a uma única estação. Detalhe em
`05-CONTRATO-CONCORRENCIA.md` §4 e `06-RELATORIO-TESTES-SINTETICOS.md` §3.

## 2. O que existe agora (e não existia)

| Artefato | O que é |
| --- | --- |
| `continuity/qf.py` | mecanismo de continuidade: 16 subcomandos, 100% stdlib, roda em Windows e POSIX |
| `continuity/build_backlog.py` | gerador determinístico da reconciliação + inventário + fila |
| `continuity/synthetic_tests.py` | suite T01–T15 com subprocessos reais |
| `continuity/synthetic-results.json` | resultado medido: 15/15, REAL=14, SIM=1 |
| `state/BACKLOG.json` | fila persistente: 43 itens, `VALID`, 1 elegível |
| `state/CURRENT-STATE.json` | checkpoint validado, 16 chaves, revalidado por releitura |
| `state/RUN-HISTORY.jsonl` | histórico append-only com detecção de linha malformada |
| `state/HANDOFF.md` | retomada legível por humano |
| `01`–`08`, `foundation-state.json` | relatórios das ETAPAS B–L |

## 3. Achados que precisam de decisão do titular

1. **Contradição documental medida.** `docs/governanca/CI-E-PRS.md:37` na **própria `origin/main`**
   declara "smoke 29 / fast 33" e cita o teste
   `test_31_fast_preserva_33_modulos_e_smoke_29`. Medido: o teste é
   `test_run_tests.py:481 test_31_fast_preserva_34_modulos_e_smoke_30` e `partition_modules()` real dá
   **fast 34 / smoke 30 / render 25 / heavy 4 (união 59)**. Correção é doc de 1 linha, exige commit →
   fora desta missão.
2. **O job antigo ainda carrega a instrução fora de contrato** ("lock com mais de 90 min = reivindique
   sobrescrevendo"). Está desativado, então não executa; se algum dia for reativado, reescrever antes.
3. **Portabilidade da fundação.** `qf.py` e a fila só existem em `.workspace/` desta estação. Sem
   commit, outro computador não pode usá-los — em conflito com a exigência de portabilidade do
   `AGENTS.md`. Proposta de destino: `tools/qoder_continuity.py` +
   `docs/planejamento/QODER-03-DRIVER.md`, em PR com o gate de docs.
4. **Três gates humanos não destraváveis por automação:** P (render real), Q (QA visual/criativo),
   V (aceite e parecer comercial). Mais a allowlist: adicionar hash continua decisão humana.
5. **Checkout principal 252 atrás e sujo.** Decisão sua (registrada na memória do projeto I-014). A
   QODER-03 precisa ler por `git show <ref>:<arquivo>` ou pela worktree, nunca pelo working tree.

## 4. Como ativar a QODER-03 (quando você decidir)

Ordem curta (detalhes e schema real em `07-CONFIGURACAO-QODER03.md`):

1. `qoder_cron list` → confirmar `5d018f81` `enabled:false` e nenhum outro task da Marca Salão ativo.
2. `qf.py --root <RAIZ>/.workspace/tmp/qoder02 domain-check` → `CLEAR`.
3. `date -u -d "+7 days" +%Y-%m-%dT%H:%M:%SZ` → `expiresAt`; `date -u -d "+2 hours" …` → `anchorAt`.
4. `getModels` → `modelKey` real (hoje, nesta estação: `efficient` é free e foi o que o job antigo usou).
5. Criar **pela UI** se quiser anexos/skills/plugins (o MCP não grava esses vínculos), com
   `executionAuthorization=false`, `outputMode=independent`, cwd = raiz oficial.
6. Registrar no primeiro `RUN-HISTORY.jsonl` os horários UTC e local da ativação.

A desativação programática está **preparada e não executada** em `07-CONFIGURACAO-QODER03.md` §7; a
alternativa manual (toggle em Automations) também.

## 5. Higiene

- Escrita versionada: **zero**. Nenhum commit, push, PR, merge, deploy, publicação, API paga.
- Escrita a `qoder_cron`: **somente `list`** (leitura). Nenhum `add`/`enable`/`disable`/`remove`.
- Arquivos criados: apenas sob `<RAIZ>/.workspace/logs/qoder-foundation/` e
  `<RAIZ>/.workspace/tmp/qoder02/`. Nenhum segredo ou dado comercial real em artefato.
- Trava desta missão: adquirida às 16:51:09Z com os 7 campos e **liberada** ao encerrar (ver
  `state/RUN-HISTORY.jsonl`).
- Exceções de transporte que eu não controlo: cache de saída de ferramentas MCP em `%TEMP%\qoder-mcp-outputs\`
  (gerado pelo harness, não por mim) e o ledger interno do plugin TaskFlow (intocado, somente-leitura).
