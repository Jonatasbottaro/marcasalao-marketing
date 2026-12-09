# 09 — Plano de finalização em ondas (QODER-06, ETAPA Z)

Cinco ondas. A ordem **não é preferência estética**: cada uma destrava a seguinte e nenhuma delas é trabalho de
automação nova. §1 da PROMPT MASTER pede ~80% do esforço no produto; as ondas 1, 3 e 4 são produto, e a onda 0 é
o pré-requisito físico para qualquer veredito valer em outra estação.

Toda referência `Q0x-Fxx` aponta para `05-FINDINGS-CONSOLIDADOS.json` (56 achados, 0 problemas de integridade
**[medido]** por `.workspace/tmp/qoder06/validate_findings.py`).

---

## Onda 0 — Regularizar a estação (pré-requisito de tudo)

**Objetivo:** sair da situação em que a máquina sob o nariz do titular responde por outro repositório.

| # | Item | Evidência | Gate |
| --- | --- | --- | --- |
| 0.1 | `git fetch origin --prune` + `git pull --ff-only` na `main` local (252 atrás) | Q06-F13 **[medido]** | titular (move ponteiro da main) |
| 0.2 | Reconciliar os 5 registros do portal que viraram `ausente` antes de versionar | `08` §A.2 **[medido]**, autoria **[não comprovado]** | titular + esta estação |
| 0.3 | Decidir o destino versionado do mecanismo de continuidade (hoje 100% em `.workspace/`) | Q06-F18 **[medido]** | titular |
| 0.4 | Realocar `audit_all_16b.json` de `%TEMP%` para `.workspace/archives/` e registrar a exceção de raiz | Q04-F13 **[lido]** | titular (remoção de arquivo fora da raiz) |
| 0.5 | ~~Remover a worktree `om` e o `<worktree>/.workspace/devlogs` que ela recebeu do `release_audit`~~ **feito nesta sessão**: `git worktree remove .workspace/worktrees/om --force` + `prune`; a árvore estava limpa e o `devlogs` saiu junto **[medido]** | Q06-F16 **[medido]** | concluído |

**Critério de saída:** `git status -sb` sem `[behind N]`; nenhuma asserção de auditoria desta missão precisando do
disclaimer "medido contra a estação"; o mecanismo existe em caminho versionado ou foi decidida sua exclusão.

**Por que primeiro:** cinco linhas da matriz de prontidão saíram invertidas porque a base era `main@local`
atrasada. Repetir auditoria sem isso é produzir a mesma inversão com outro carimbo.

---

## Onda 1 — Produto que já está pronto e só falta versionar

**Objetivo:** transformar trabalho existente em ativo portável, sem escrever código novo.

| # | Item | Evidência | Esforço |
| --- | --- | --- | --- |
| 1.1 | Versionar os 6 entregáveis NS-001 (`editorial-v2/INDICE-ENTREGA.md`, `pedido-editorial-v2.video-request.json`, 4 arquivos `04-legendas/ns001_*studio_bella*`) | `08` §A.3 **[medido]** — fora do Git desde 25/11 | mínimo |
| 1.2 | Conferir se `v2` e `v21` são versões distintas (mesmo tamanho 1.073/1.542) e registrar qual é a vigente | **[medido]** | mínimo |
| 1.3 | Decidir `render_local.py` (correção de range `scale=out_range=limited` após o libass) — validar com render no grupo render, não com leitura | `08` §A.1 **[medido]** | pequeno |
| 1.4 | Levar a guarda de subtipo de mídia (`PRESET_MEDIA_SUBTYPE_MISMATCH`, fecha A-04) e as 2 provas `tools/ci_studio_preset_*_proof.py` para o branch | `08` §A.4 **[medido]** | pequeno |
| 1.5 | Decidir skills/`.qoder/`/`skills-lock.json`: versionar ou ignorar localmente (nunca editar o `.gitignore` versionado de passagem) | AGENTS.md **[lido]** | mínimo |

**Critério de saída:** um clone novo em outra estação contém as entregas NS-001 e a guarda de mídia.

---

## Onda 2 — Gates que hoje afirmam o que não medem

**Objetivo:** o caminho padrão precisa dizer a verdade antes de qualquer homologação depender dele.

| # | Item | Defeito | Critério de aceite |
| --- | --- | --- | --- |
| 2.1 | `video_studio.check_readiness`: incluir `frontendBuild` (e `platformBuild` com origem separada) no cálculo de `ready` | Q06-F12 **[medido: `origin/main:665` tem a mesma forma da branch]** | `ready=true` impossível com bundle ausente; teste de regressão cobrindo o caso |
| 2.2 | Mover 1 asserção de `--clean` do grupo render para o fast | Q06-F14 **[medido: `test_video_studio.py:189/:495` só em render]** | a política comercial mais importante do projeto tem rede de regressão no gate padrão |
| 2.3 | Contar `NO_ELIGIBLE_WORK` no circuito: um run que termina sem trabalho elegível não grava campo `breaker` nenhum | Q06-F10 **[medido: linha 8 do RUN-HISTORY sem `breaker`]** | o sintoma crônico pode alcançar o limiar; teste de regressão |
| 2.4 | Validar o esquema das linhas de `RUN-HISTORY.jsonl` na escrita e no consumo | Q05-F24 **[medido: 10 linhas, todas sem `eventId`/`schemaVersion`/`eventType`/`startedUtc`; `result` em 4 grafias]** | consumidor não precisa adivinhar formato |
| 2.5 | `release_audit`: resolver `.workspace` contra a raiz do projeto, não a worktree auditada | Q06-F16 **[medido: 8 `MIDIA_ORFA` inexistentes na worktree, existentes na estação]** | um branch limpo não é reprovado por lixo local |
| 2.6 | Não parar no primeiro gate: `release_check` roda os 9 e reporta a matriz | Q06-F06 **[medido: `break` em :355/:367]** | `unit_tests`/`e2e` executam mesmo com higiene reprovada |
| 2.7 | Implantar os candidatos de F22/F24 (disciplina de raiz + história com esquema) numa janela sem tick | `03-HARDENING-F22-F24.md` **[medido: 42/42 no candidato, driver vivo não substituído]** | atestação renovável com consulta real |

**Critério de saída:** os 4 comandos oficiais da Etapa T produzem veredito confiável sem leitura manual de JSON.

---

## Onda 3 — Camada de presets (o produto do R4.2 em si)

**Objetivo:** fechar o que impede um preset de ser usado por um operador humano.

| # | Item | Estado |
| --- | --- | --- |
| 3.1 | **Unificar vocabulário de mídia entre UI e contrato** — hoje nenhum arquivo é cadastrável pela interface | Q05-F20 (P1) **[medido]** — **este é o bloqueio real da fase K** |
| 3.2 | Plugar `verifyPresetMediaFiles` no fluxo de produção **ou** retirar a alegação de enforcement | Q06-F03 (P1) **[medido: importers só de teste]** |
| 3.3 | Decidir as 8 mídias órfãs e as 84 declaradas ausentes | Q06-F05 (P1) **[medido]** |
| 3.4 | Decidir a allowlist `c1efc9a4…` (gate de proveniência) | Q05-F19 / `06-QUALITY-AGENT-HOMOLOGACAO.md` **[medido]** |
| 3.5 | Escolher se `status: "experimental"` do único preset pode ser vitrine comercial | `R42-FASE-G.md:280` **[lido]** |
| 3.6 | Refazer N.1–N.3 com carimbo honesto e destino versionado | Q06-F07 (P1) **[medido: 9 arquivos citados não existem]** |

**Critério de saída:** um operador cadastra mídia, o gate de mídia roda de verdade e a prova existe em caminho
versionado. Sem 3.1 não há demonstração possível de 3.5.

---

## Onda 4 — Execução real e homologação humana (Fases P, Q, R)

**Objetivo:** prova de fogo. Nada aqui é substituível por auditoria de código.

1. Autorizar **uma** janela de render (grupo render + FFmpeg + HyperFrames) com destino e carimbo reais — Fase P.
2. QA visual e criativo **exclusivamente do titular** — Fase Q; roteiro em `10-ROTEIRO-HOMOLOGACAO-TITULAR.md`.
3. Fluxo do operador humano ponta a ponta (criar → cadastrar mídia → preview → exportar → pacote) — Fase R,
   depende de 3.1.
4. Verificação de entrega física (`delivery_package`/`delivery_verify`) sobre artefato real, com `ffprobe`
   confirmando ausência de faixa de áudio — política VIDEO CLEAN **[lido: AGENTS.md `:141`/`:149` de
   `origin/main`]**.

**Critério de saída:** ao menos uma campanha aprovada pelo titular com evidência versionada.

---

## Onda 5 — Fechar o programa R4.2 (Fases S, T, U, V)

1. Índice documental na fronteira real (hoje `MAPA-DOCUMENTAL.md:76` diz "Fase B") — Q06-F09.
2. Integrar os 15 docs que a branch acrescenta sobre `origin/main` quando houver decisão de merge.
3. Commits/PR do slice de 50 commits — Fase U, **só com autorização** (§4).
4. Relatório V.1–V.15 (:1909–:2018) — Fase V; esta QODER-06 é insumo, não substituto.

---

## Distribuição de esforço proposta (o §1 pede ~80% no produto)

| Bloco | Ondas | Esforço proposto |
| --- | --- | --- |
| Produto (conteúdo, preset, render, homologação) | 1, 3, 4 | **~80%** |
| Confiabilidade dos gates | 2 | ~15% |
| Casa (estação, raiz, armazenamento) | 0, 5 | ~5% |

A onda 0 é curta mas **bloqueia as outras quatro**: enquanto a estação estiver 252 commits atrás, toda
afirmação sobre "o que a main tem" precisa de asterisco, e foi exatamente isso que produziu cinco invertidos nesta
missão.

## Dependências entre ondas

```
0 ──> 1 ──> 3 ──> 4 ──> 5
 └───> 2 ────────^
       (2.1/2.2 são pré-requisito de 4: sem gate honesto não há homologação)
```
