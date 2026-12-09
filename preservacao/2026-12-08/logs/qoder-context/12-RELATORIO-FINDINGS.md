# 12 — Relatório de findings (QODER-05, sem duplicar QODER-04)

QODER-05, ETAPA I/Q + §30 I. Os 14 achados da QODER-04 ficam **preservados** como estão em
`.workspace/logs/qoder-quality/09-FINDINGS.json` (14 itens, `correcoesAplicadas: 0`, motivo
registrado: "a missão proíbe alterar a main, abrir PR, alterar allowlists e alterar código do
produto") **[medido]**. Nada reaberto, renumerado ou reclassificado aqui. Os achados novos desta
missão usam o prefixo **Q05-F** e **cross-referenciam** em vez de repetir.

## 1. Preservação (Q04-F01..F14) **[medido: `findingId`, `severity`, `state` no registro]**

| id | sev | título curto | estado |
| --- | --- | --- | --- |
| Q04-F01 | P2 | doc de CI declara faixas desatualizadas e cita teste inexistente | aberto |
| Q04-F02 | P3 | nome do teste de contrato contradiz asserções na main local | aberto |
| Q04-F03 | P2 | `--full-tests` não exige render; pulos sem sinal | aberto |
| Q04-F04 | P2 | runner agrega pulados sem registrar motivos | aberto |
| Q04-F05 | P2 | `breaker-close` fecha circuito com bloqueios alheios abertos | **não aplicado** |
| Q04-F06 | P3 | travas com nome de órfão não bloqueiam o `domain-check` | aberto |
| Q04-F07 | P2 | `requireSrt=false` no tenant `marca-salao` × regra VIDEO CLEAN | **decisão do titular pendente** |
| Q04-F08 | P3 | evidências do backlog resolvem só na worktree da missão | aberto |
| Q04-F09 | **P1** | automação recorrente depende de atestação de 24 h que o ambiente agendado não renova | **não resolvido** (ver F05) |
| Q04-F10 | P2 | checkout principal 252 atrás e sujo infla diff de auditoria | **confirmado nesta missão** (ver F10, doc 09) |
| Q04-F11 | P3 | scripts de prova com portas fixas e fora do workflow de CI | aberto (ver doc 07 §6) |
| Q04-F12 | P2 | execução supervisionada escreveu timestamps em `/tmp` e removeu | aberto (declaração obrigatória no handoff) |
| Q04-F13 | P2 | `npm audit` do clone `salao02` mantido em `%TEMP%` | **ainda presente**: 17.551 B, mtime 19:22:12Z, sha256 `6b72e49c…` **[medido]** |
| Q04-F14 | P3 | checkpoint com `completed` × backlog em `awaiting_validation` | aberto |

## 2. Findings novos da QODER-05

### Q05-F01 (P1) — `--raiz` implícito no CWD torna o `domain-check` fail-open
**[medido, experimento diferencial]** Rodando `domain-check` de dentro de
`.workspace/worktrees/r42`: baseline (raiz = worktree) reporta `locks: []` — ausência de bloqueio
por **vacuidade**, não por saúde. **Impacto:** o gate mais importante de portabilidade pode
"passar" porque não viu nada. **Correção preparada:** `discover_root()` + recusas
`raiz-nao-resolvida`/`raiz-inexistente` (doc 06 P-3); **não aplicada no módulo ativo**.

### Q05-F02 (P1) — nenhuma primitiva de confinamento de caminho
**[medido: ausência em `qf.py`; CTX-13/14]** Evidência e atestação aceitam `..` e absoluto fora da
`<RAIZ>`; junção apontando para fora é aceita. Colide com a regra de armazenamento do AGENTS.md.
**Correção preparada:** `inside_any()`/`root_file_exists()` + 6 pontos de chamada.

### Q05-F03 (P2) — identidade de estação embutida em código permanente
**[medido: `qf.py:52-53` UUIDs, `:519` `OLD_LOCKS`]** Em outra estação o gate de "job antigo
desativado" compara um UUID inexistente. **Correção preparada:** plano de controle (CTX-17).

### Q05-F04 (P2) — divergência entre `revision` durável e o painel da conversa
**[histórico + medido em 07/12]** `revision 145` (fechamento de T-054, abertura de T-066/T-067)
nunca foi ao disco (durable = 144); a linha de monitor que reportei como "observada" (`rev=146`)
**não existia** — dedução registrada como medição, 2ª ocorrência. **Asserção de política:** o array
`events` em disco é a autoridade; painel é cache. Sem correção de mecanismo possível daqui.

### Q05-F05 (P1) — renovação de atestação é ponto único de falha operacional
**[medido + histórico]** Teto `ATTESTATION_MAX_HOURS = 24` e o ambiente agendado não expõe
`qoder_cron`; logo o emissor da prova é sempre externo ao ciclo. Consequência medida: 7 recusas de
tick em 07/12 e a fila inteira parada. **Não duplica Q04-F09** — F09 descreve a dependência; aqui
o achado é que **a falha da renovação bloqueia serviço útil, não só escrita**, e que nenhuma
alternativa (janela maior, multi-host, `prevista`) está decidida **[doc 05 §4]**.

### Q05-F06 (P1) — posse de plano sem watchdog e sem recuperação chamada
**[medido: bundle do plugin]** `taskflow_pause` não exige `attemptId`, mas a guarda de posse aceita
somente raiz/`executionSessionId`/`Ke`, todos da conversa dona (`62da5fb5…`); `recover()` existe
**sem nenhum ponto de chamada**. Resultado: sessão fria retém o plano e reiniciar o MCP não
destrava. **Recuperação determinística conhecida** (pause pela própria conversa) mas manual.

### Q05-F07 (P2) — `gate-check` devolve `CLEAR`/exit 0 com atestação inválida
**[medido: CTX-05 e CTX-16]** Com atestação expirada **e** de outra estação, `attest-verify` lista
os problemas, `domain-check` bloqueia com exit 2, mas `gate-check` retorna `CLEAR` com exit 0.
Quem consome só o `gate-check` vê saúde. **Não alterei a semântica** (fora da autorização);
política passa a exigir `domain-check` **[doc 05 §2]**.

### Q05-F08 (P2) — backlog carrega caminho absoluto de máquina
**[medido: campo de evidência em `BACKLOG.json`]** Amplia Q04-F08 (que era "resolvem só na
worktree"): aqui o problema é o **valor literal** impedir versionamento do próprio backlog (doc 03
§3, transformação T-2 do doc 08 §3).

### Q05-F09 (P2) — evidência do BK-14 descreve estado anterior à correção não commitada
**[medido: worktree `1b2cdbe`, `commitado: false`]** A-04 foi corrigido no validador físico e a
matriz executada (29 linhas, 27 recusas), mas o texto de evidência do backlog segue relatando o
comportamento antigo, e **nenhum commit existe**. Quem ler a fila sem a worktree conclui algo
diferente de quem mediu **[doc 01 §4]**.

### Q05-F10 (P2) — contagens de teste em documento divergem da medição
**[medido por grep: `docs/contexto/ESTADO-ATUAL.md:287,341`, `:33-34`,
`docs/arquitetura-fabrica.md:472`, 2 auditorias]** Valores 169/354/416/422/626/651/709/755/807/994
contra o executado nesta estação: `--fast` 555/0/0/3, platform 1138/1131/0/7, `npm test`
1139/1132/0/7, suítes 18/18+18/18. **Risco:** um agente retoma e "confirma" um gate por documento.
**Política preparada:** nº de teste só com comando + data UTC + SHA (doc 08 §1.3).

### Q05-F11 (P1) — o contrato de continuidade **não existe na main**
**[medido: `git ls-tree -r origin/main \| grep -iE "qoder\|R42"` → vazio; 15 arquivos `R42*` só em
`feat/r42-presets-comerciais`; `docs/operacao/` ausente]** O AGENTS.md manda retomar por
`docs/contexto/README.md` e a memória trata `R42-DRIVER.md` como canônico. Estação nova que clone a
main **não encontra** contrato, fases nem runbook **[doc 11 §1]**. É o gargalo real de
continuidade multiagente — maior que o código.

### Q05-F12 (P2) — 19 devlogs + `contexto_projeto.md` fixam raiz de outra estação
**[medido: `ls .workspace/devlogs/*.md` = 19; conteúdo `D:/MEGA/Marketing/...`]**
Viola a redação portável de 12/11/2026. Não são versionados, mas são lidos por agentes e viram
"verdade" de sessão **[doc 11 §3]**.

### Q05-F13 (P2) — `relevantState` volátil dentro do fingerprint do circuito
**[medido: `qf.py:1180-1193`** O fingerprint inclui estado que muda a cada checkpoint; dois
bloqueios da mesma causa podem não somar, e a contagem que deveria abrir o circuito pode nunca
chegar ao limiar. Distinto de Q04-F05 (fechamento com bloqueios alheios). **Correção preparada
parcial:** patch P4 trata expiração prevista, não o fingerprint.

### Q05-F14 (P3) — delegação a subagente sem orçamento de tokens declarado
**[medido: 751k / 922k / 1.885.509 tokens em três invocações desta missão]** Sem teto, a economia
de inferência pedida no §13 fica sem contrato. Proposta no doc 04 §5 (≤300k por auditoria,
relatório <4k); **não imposta** a agentes existentes **[§5]**.

### Q05-F15 (P3) — checkpoint aceita `HEAD` inexistente (revalidação ausente)
**[medido: CTX-08 → `NAO_COMPROVADO`]** `head`/`branch` são texto livre; o driver não chama Git por
contrato de stdlib puro. Handoff obsoleto passa. **Trabalho da QODER-06:** comando `handoff-check`
fora do mecanismo, ou regra explícita no protocolo de retomada.

### Q05-F16 (P3) — fase N do R4.2 sem índice
**[medido: nenhum README cita `R42-FASE`]** sub-item de F11; listado separadamente porque a
correção é de 1 linha no índice assim que a branch for integrada.

### Q05-F17 (P2) — root da trava ≠ root do estado
**[medido 21:42Z]** A trava viva do driver mora em `.workspace/tmp/qoder02/RUN.lock`, enquanto o
estado (`BACKLOG.json`, `CURRENT-STATE.json`, `BLOCKERS.json`, atestação) mora em
`.workspace/logs/qoder-foundation/state/`. Um auditor que conferir só o caminho do estado, ou o da
missão anterior (`r42/`), conclui **"sem trava"** quando há uma trava viva — foi exatamente o erro
que cometi às 21:39Z e 21:41Z, corrigido pelo disparo real das 21:42:48Z. O candidato portável não
previne isso: `--root` e `--raiz` continuam sendo dois caminhos independentes escolhidos por quem
chama. **Correção proposta (não aplicada):** o `lock-status` do driver deveria reportar o root que
usa, e o runbook listar os dois caminhos **[doc 14 passo 1]**.

### Q05-F18 (P2) — janela de 12 min sem sinal de vida e heartbeat fora do teto contratual
**[medido 21:42Z→21:57Z]** A sessão agendada `aa931d3f…` adquiriu a trava às **21:42:48.450Z** com
`heartbeatUtc: 21:42:48.451Z` e só renovou às **21:55:20.809Z** - **12 min 32 s** depois, acima do teto
que o próprio contrato do job fixa: "`lock-heartbeat` a cada passo relevante e **no mínimo a cada 10
minutos**" **[medido: texto da instrução do cron + `stat`/`cat` da trava]**. Durante essa janela o
`mtime` da trava era idêntico ao da aquisição **[medido às 21:53:40Z]**, e foi exatamente isso que me
fez concluir, erradamente, que o run estava parado - eu cheguei a redigir este achado como "heartbeat
nunca renovado", alegação **refutada pela medição das 21:57Z** e corrigida aqui **[registro de erro
próprio: a primeira redação estava em `### Q05-F18 (P2) — heartbeat nunca renovado…`]**. O run estava
produtivo: `tools/ci_studio_preset_flow_ui_proof.py` escrito na worktree às 21:54:43Z **[medido]**.
Duas consequências ficam de pé: (1) **falta de sinal positivo de vida** - entre dois heartbeats o
auditor não tem nada que distinga "trabalhando" de "abandonado", e a idade da trava é sinal **negativo**
confiável só acima de `--max-age-min 90` **[medido: `qf.py:1331-1332`]**; enquanto o intervalo
observado (12,5 min) mantém `c0`/`c1` falsos, um run que esqueça o heartbeat numa fase longa de
navegador passa a satisfazê-los **por relógio** contra dono vivo, sobrando apenas `c2`/`c3`, que o
reclamante **auto-afirma** por flags (`--no-running-item`, `--session-inactive`) **[medido:
`qf.py:378-404`, `qf.py:443-446`]**; (2) **cadência não verificada por nada** - o `lock-heartbeat` é
etapa de prompt, não do código: `lock-acquire` grava o heartbeat inicial e nenhum comando obriga o
seguinte **[medido: `qf.py:415-424` não agenda renovação]**. Atenuações medidas: a trava derrubada é
preservada como `RUN.lock.orphan-<UTC>.<runId>` antes da substituição **[medido: `qf.py:454-459`]** e
o backlog mantém um item `running` do mesmo dono, o que torna `c2` falsa para quem conferir **[medido]**.
**Correção proposta (não aplicada):** (a) `state-write`/`history-append` renovarem o heartbeat
automaticamente, para o caso de trabalho longo entre passos; (b) `lock-status` reportar
`heartbeatAgeMin` com rótulo explícito "acima do teto contratado" em vez de só a idade; (c) runbook
orientar corroborar vida do run por mtime dos arquivos de trabalho, porta em escuta e sessão ativa **[doc 14]**.

### Q05-F19 (P2) — ferramenta viva da missão anterior lê o root errado e reporta `lock=ABSENT` com trava ativa
**[medido 21:57Z]** `tmp/r42/watch/n-state.mjs` é um watcher **somente-leitura da Fase N** ainda ativo
nesta estação: reescreve `tmp/r42/watch/n.prev.new` a cada ~2 min (mtimes 18:52:06Z, 18:55:53Z,
18:57:23Z local) e grava `lock=ABSENT | T-054=running | T-063=completed | T-064=pending | T-065=pending |
head=1b2cdbe` **[medido: conteúdo do arquivo]**. A constante `LOCK` do script aponta para
`.workspace/tmp/r42/RUN.lock` **[medido: `n-state.mjs:8`]**, root que **não é** o do driver QODER-03
(`.workspace/tmp/qoder02/`) - logo, enquanto a trava `aa931d3f…/62979d4b…` estava viva, a própria
ferramenta de observação do projeto afirmava "sem trava". Isso **reproduz por uma ferramenta externa o
erro que cometi às 21:39Z/21:41Z [Q05-F17]**: a ambiguidade de root não é armadilha só de auditor novo,
está embutida num script em uso. O script pertence a outra sessão (anterior a esta missão); **não foi
criado, alterado nem encerrado por mim [proibição: matar processo que não seja seu]**, e fica declarado
como escritor externo ativo no handoff. **Correção proposta:** apontar `LOCK` para o root do driver ou
ler os dois, e rotular a saída com o root conferido **[doc 14 §2]**.

### Q05-F20 (P1) — UI e contrato de mídia do preset usam vocabulários disjuntos: nenhum arquivo é cadastrável pela interface
**[medido 22:09:55Z: `logs/r42/runs/n4-run-stdout.log`, 127 linhas, mtime 22:06:45Z — log escrito
pela sessão agendada `aa931d3f…`, não por esta missão]** A prova N.4 terminou
`studio-preset-flow N.4 UI proof ok`, mas o próprio campo "intervenções técnicas" do log registra que
**nenhum arquivo foi cadastrado pela área de Mídias**: o formulário oferece as origens
`imported-manual`, `external-tool`, `screenshot`, `photo`, e o contrato do preset aceita somente
`screen-capture` e `tenant-asset-library` - **conjuntos sem interseção**. As capturas entraram como
arquivos soltos em `.workspace/studio/works/q03-n4-doador/media/`, contornando a interface **[medido
no log]**. **Impacto:** o "fluxo operacional pelo Studio" que a fase N se propõe a provar **não é
percorrerível por um operador real** para mídia; ele só passou porque a prova escreveu no sistema de
arquivos. É exatamente o tipo de lacuna que N.4 existe para revelar, e é P1 porque invalida a
conclusão de que o fluxo está pronto. **Não apliquei nenhuma correção** (fora da autorização; é
código de produto). **Trabalho da QODER-06:** reproduzir a recusa pela rota oficial, decidir se o
formulário ganha `screen-capture`/`tenant-asset-library` ou se o contrato aceita os nomes antigos, e
escrever o teste de regressão que falha hoje. Registro paralelo: o mesmo log mostra HTTP 400 ao
cadastrar o projeto `marca-salao` ("pertence a um projeto de exemplo versionado") **[Lacuna 4, doc
01 §3]**.

**Corroboração independente [medido 22:16:06Z]:** a 7ª linha do histórico, escrita pela mesma sessão em
momento diferente, registra nos seus `achados` que **"mídia registrada chega como `studio-work` e o
preset não admite; só arquivo não cadastrado passa"** (F5/F6 do run) e que **"o cadastro do projeto com
`id` do tenant é recusado por ser id de exemplo versionado"** (F1). São duas observações do mesmo
defeito feitas por outro caminho (clique na área de Mídias, não no diálogo do preset), o que **eleva a
confiança em F20 sem depender de log de terceiro isolado**. O run ainda acrescentou dois defeitos que eu
não tinha: **F3** (`works/create` recusa o projeto de exemplo por destinos locais) e **F8** (filtro da
fila se perde quando o trabalho não tem tentativa) **[medido: conteúdo da linha]**.

### Q05-F21 (P2) — **ALEGAÇÃO ORIGINAL REFUTADA**: o contrato fecha, mas 9 min 21 s depois da prova, e a janela sem sinal é indistinguível de run morto
**[redação inicial, 22:10:34Z e 22:14:23Z]**: "run produtivo que não fecha o próprio contrato -
trabalho real sem `result` no histórico". **[refutado pela medição de 22:16:26Z]**: o run **fechou
tudo** - `BACKLOG.json` 22:15:06Z (`running → awaiting_validation`, 43 itens, 0 perdidos),
`CURRENT-STATE.json` 22:15:49Z (`state-write ACCEPTED com ownership verified`), **7ª linha em
`RUN-HISTORY.jsonl` às 22:16:06Z com `result: PROGRESSED`, `runId 62979d4b…` igual ao da trava**,
`BLOCKERS.json` 22:16:19Z e **trava liberada** (arquivo ausente) às 22:16:26Z, sem órfão novo. É a
**3ª alegação minha desta missão derrubada por medição própria** (depois de "rev=146" [F04] e de
"heartbeat nunca renovado" [F18]) - registrada aqui como está, não reescrita.

O que sobra, e é o achado real: **entre a prova `ok` (22:06:45Z) e o primeiro registro de contrato
(22:15:06Z) houve 8 min 21 s em que o estado do driver não continha nenhum sinal de que trabalho
existia** **[medido]**. Nessa janela as três fontes que um auditor consulta diziam "nada aconteceu":
histórico parado, backlog parado, checkpoint velho. A prova só era visível em `r42/runs/` - fora do
root do contrato. Somando: prova → trava liberada = **9 min 41 s**; prova → primeira escrita de
estado = **8 min 21 s**; e nenhum heartbeat cobriu essa fase (22:07:17Z foi o último antes da
liberação). **Causa [deduzido de `qf.py`]:** o contrato não tem noção de "fase de trabalho em
andamento sem passo registrado"; `lock-heartbeat` é etapa de prompt (F18) e `history-append` só
acontece no fim. **Correção proposta (não aplicada):** (a) `lock-status` reportar
`ultimoSinalDeTrabalhoUtc` derivado do mtime mais novo entre os caminhos de evidência do item, em vez
de só idade da trava; (b) `history-append` em dois pontos (`prova-concluida` e `fechamento`), para o
estado mudar quando o trabalho muda; (c) runbook: **nunca concluir "run morto" por ausência de
`result` antes de `--max-age-min 90`** **[doc 14]**. Mantém-se a política de medição: **G22/L contam
`result` no histórico, não log de terceiro** - regra que se provou correta, porque às 22:14Z ela me
impediu de declarar a execução limpa antes da hora.

### Q05-F22 (P2) — evidência do run gravada dentro da worktree, com `.workspace/` aninhado, e nenhum run log no root do driver
**[medido 22:16:26Z]** A 7ª linha do histórico aponta três evidências: duas delas resolvem em
`.workspace/worktrees/r42/.workspace/logs/r42/runs/` (`2026-12-07T2212Z-N4-fluxo-operacional-ui.md`,
9.642 B, 22:14:46Z; `n4-navegador.json`, 11.769 B, 22:06:44Z) - isto é, **um segundo `.workspace/`
criado dentro da worktree**, porque o caminho foi escrito relativo e a sessão tinha cwd na worktree
**[medido: `ls` nos dois caminhos]**. A terceira (`n4-fast-suite.json.log`, 7.542 B, 22:13:09Z) está no
root correto (`.workspace/logs/r42/runs/`). Consequências verificáveis: (1) **a mesma execução tem
evidência em dois lugares diferentes**, e quem audita só o root do projeto **não encontra o log
narrativo do run** - a cópia em `.workspace/logs/r42/runs/2026-12-07T2212Z-…md` **não existe
[medido]**; (2) a evidência morre com a worktree, e removê-la (obrigatória na limpeza de AGENTS.md)
destrói a única prova do N.4; (3) `.workspace/` dentro de worktree não é ignorada por
`.git/info/exclude` do checkout principal, então **pode aparecer como não rastreado na branch** -
amplia Q04-F08 e Q05-F08 em vez de repeti-los. Adicional **[medido]**: para exec3 **nenhum** arquivo
foi criado em `logs/qoder-foundation/runs/` (exec2 criou `2026-12-07T2050Z-q03-run2-n5.md`), ou seja, o
próprio runbook do driver perdeu uma convenção entre execuções. **Correção proposta:** o candidato
portável resolver caminhos de evidência **sempre** contra `--raiz` (não contra cwd) e recusar escrita
que resolva dentro de `.workspace/worktrees/*/` (`evidencia-na-worktree`); suíte já tem CTX-13/14 para
contenção de caminho **[doc 06]**.

### Q05-F23 (P3) — a própria suíte de contexto decodifica saída de processo com o codepage da locale

**[medido 22:26Z, reexecução da suíte]** Rodando
`staging/tools/tests/test_qoder_continuity.py` nesta estação aparece, no meio da execução,

```
Exception in thread Thread-117 (_readerthread):
  File "C:\Python315\Lib\subprocess.py", line 1780, in _readerthread
  UnicodeDecodeError: 'utf-8' codec can't decode byte 0x87 in position 3: invalid start byte
```

0x87 é **`í` em cp850** - a linha de sucesso do `mklink` em console pt-BR ("Símbolo vinculado criado
para…"). Duas chamadas da suíte capturam saída sem `encoding=`:
`tests/test_qoder_continuity.py:286-287` (`cmd /c mklink /J`) e
`tests/test_qoder_continuity.py:661-662` (auxiliar `git -C`). As demais (:154-155, :431-433) usam
`encoding="utf-8", errors="replace"` e não quebram. Impacto medido: **nada no veredito** - o caso
CTX-14 passou porque `p.returncode == 0` **e** `os.path.exists(link)` são verificados antes de ler
qualquer texto, e a junção foi criada de fato **[medido]**. O risco está no ramo de falha: se o
`mklink` recusar (sem privilégio, por exemplo), o thread leitor morre, `p.stderr` volta `None` e a
linha `p.stderr.strip()[:120]` (:290) levanta `AttributeError` - o motivo da indisponibilidade vira
erro de suíte em vez de `NAO_COMPROVADO` registrado. No auxiliar `git` (:661), `.stdout.strip()` tem a
mesma forma e é justamente o que CTX-20 usa para afirmar "nada commitado/enviado". **Correção
proposta (pequena, só na suíte):** passar `encoding="utf-8", errors="replace"` - ou
`encoding=os.cpuencoding` - nas duas chamadas e defender `None` antes de `.strip()`. Não altera o
mecanismo nem o contrato; é robustez do coletor de prova **[Q05-F23, P3]**.

Observação de procedimento, do mesmo run **[medido]**: sem `QODER_CTX_BASE` apontando para `qf.py`, a
suíte reporta **19 executados + 1 omitido** - CTX-19 dá `skipTest("linha de base ausente")` e
classifica a equivalência como `NAO_COMPROVADO`. É o comportamento correto (recusar comparação sem
duas implementações), mas significa que **"20/20" só vale com a variável definida**: com
`QODER_CTX_BASE=<raiz>/.workspace/logs/qoder-foundation/continuity/qf.py` a saída é 20 casos, 0 falhas,
0 erros, 0 omitidos, exit 0, REAL 15 / SIMULACAO 4 / NAO_COMPROVADO 1 **[medido 22:26Z]**.

### Q05-F24 (P2) — `RUN-HISTORY.jsonl` não tem schema: a exec4 escreveu uma linha que os consumidores da exec3 não lêem

**[medido 23:45:36Z → 23:46:54Z, execução 4 observada ao vivo]** O `history-append` do mecanismo aceita
**qualquer JSON**: `qf.py:1255-1267` faz `json.loads`, `setdefault("at", utcnow())` e anexa a linha —
sem exigir `kind`, `runId`, `verdict`, sem vocabulário fechado de `result` e sem checar que a
`evidence` exista. Consequência medida nas 8 linhas do histórico real: **4 formas diferentes** —
linhas 1-2 (`kind: foundation`, `result: IN_PROGRESS`/`COMPLETED`), 3-4 (sem `kind`, `result:
completed` **minúsculo**), 5-7 (`kind: agendada-qoder03-execN`, 13-16 chaves, `verdict`,
`nextEligible`, `achados`, `backlog`, `breaker`, `selected`, `experimental`) e a **linha 8 com 8 chaves**
(`at, evidence, lock, note, result, runId, sessionId, taskId`) — `kind` ausente, `nextEligible` ausente,
`note` inédita. O impacto não é teórico: **o vigia que esta missão escreveu para observar o tick
reportou `kind= None` e `nextEligible= None`** ao ler a linha 8 com os acessores da linha 7, e a
conclusão errada seguinte seria "o run não registrou elegibilidade" **[medido: saída do evento
23:45:51Z]**. Isso é a Q05-F21 invertida — lá eu li estado demais de menos sinal; aqui o sinal existe e
o campo não está onde o contrato anterior ensinava a procurar.

Segundo componente **[medido]**: a **ordem do fechamento não é invariante**. Exec3: backlog →
state-write → history → breakers → lock. Exec4: state-write → history → lock-release → **run log com
mtime 23:46:17Z, 41 s depois do `at` da linha que o cita** (23:45:36Z). Nada no mecanismo impõe
sequência, e a linha cita evidência **sem congelá-la**: um hash no momento do `append` teria fixado o
conteúdo; do jeito que está, a prova citada pode ser reescrita depois de registrada sem deixar rastro.
A referência não é falsa (o arquivo existia e foi finalizado depois — [medido: mtime + o próprio log]),
mas não é **verificável** como estava quando foi citada.

**Correção proposta (mecanismo, fora do escopo autorizado aqui):** `history-append` validar um schema
mínimo obrigatório (`kind`, `runId`, `sessionId`, `taskId`, `result` ∈ enum fechado
`{PROGRESSED, BLOCKED, NO_ELIGIBLE_WORK, COMPLETED, IN_PROGRESS, …}` com caixa única), recusar linha
sem `evidence` existente, e gravar `evidenceSha256` de cada arquivo no instante do `append`. Com
`result: NO_ELIGIBLE_WORK` já em uso real, o enum precisa incluí-lo — **não** é valor inventado pela
sessão **[medido: `qf.py:1051` imprime exatamente essa string]**.

## 3. Correção de alegação recebida (não é finding, é registro)

A alegação "`MAPA-DOCUMENTAL.md:127` tem link quebrado", recebida via subagente de auditoria, foi
**refutada** por varredura própria: 0 links relativos quebrados em `docs/**/*.md` + AGENTS.md +
WORKFLOW.md, e a linha 127 é texto de inventário **[medido, doc 11 §5]**. Da mesma forma, "duas
árvores de evidência (87 × 3 arquivos)" estava errada: contagem real 35 (`qoder-foundation`) e 130
(`r42`); 87 é o número de arquivos `docs/` divergentes entre HEAD local e `origin/main`.

## 4. Resumo por severidade **[medido: contagem da própria lista, conferida linha a linha]**

| prefixo | P1 | P2 | P3 | total |
| --- | --- | --- | --- | --- |
| Q04 (preservados, 14 no registro) | 1 | 8 | 5 | **14** |
| Q05 (novos desta missão) | 6 | 14 | 4 | **24** |

Q05 P1 = F01, F02, F05, F06, F11, F20. Q05 P2 = F03, F04, F07, F08, F09, F10, F12, F13, F17, F18,
F19, F21, F22, F24. Q05 P3 = F14, F15, F16, F23.

## 5. Correções aplicadas

**Nenhuma em código de produto e nenhuma no mecanismo ativo** **[medido: sha de `qf.py` inalterado
`6f06639a…`; `git status --short` só com `M tools/render_local.py` preexistente]**. As correções
desta missão existem como **candidato em staging** (F01, F02, F03, parcialmente F13) e como
**política escrita** (F04, F05, F07, F10, F14). Zero findings Q04 foram "fechados" por relatório
produzido **[§28: não declarar sucesso global com base apenas em relatórios]**.
