# 06 — Prompt da automação QODER-02 (plano próprio, trava de 7 campos, expiresAt)

Sessão `30051992-5fc6-4e1f-918b-e375f352f681`, 2026-12-07T15:58Z–16:05Z.
**Nenhum job foi criado.** Nenhuma chamada de escrita a `qoder_cron` foi feita nesta etapa (`add` = zero).
Este arquivo é texto para revisão do titular. A criação é decisão e ato posteriores, do titular.

Base factual: `01-ESTADO-AUTOMACAO-ANTIGA.md`, `03-ESTADO-TASKFLOW.md`, `04-HANDOFF-PROXIMA-FASE.md`
desta mesma pasta, e o contrato canônico lido em
`.workspace/worktrees/r42/docs/planejamento/R42-DRIVER.md` (linhas 126–194 = trava; 195–218 =
isolamento, proibições, limites, evidência, handoff).

## 1. Por que cada regra existe (defeito observado → regra na QODER-02)

| Medido na QODER-01 | Risco que produziu | Regra adotada aqui |
| --- | --- | --- |
| O plano herdado é `e059b26c…`, **título de outra missão** (I-016F), raiz `62da5fb5…`, trocou de raiz **13×** (`qoder-attach` = 13 eventos) | a posse do plano pertencia à última sessão que o reivindicou, não à automação | **plano próprio** com título exato; `taskflow_attach` **proibido**; proibido tocar qualquer outro plano |
| `T-054` `running` há 10 h sem dono trabalhando; `plan.active` retido por sessão `cold` | nenhum item alcançável por sessão nova (`busy` / `forbidden`) | TaskFlow **não é gate**: a fonte da verdade é a evidência versionada na branch; ledger congelado não bloqueia a missão |
| `recover()` implementado e com **zero pontos de chamada**; `automaticWake: false` | deadlock sem mecanismo suportado de saída (defeito I-22) | trava de arquivo com posse por `runId` + sentinela de ticks bloqueados; nunca depender do plugin para destravar |
| Trava escrita fora do contrato (`>`, sem `runId`/`host`) e capturada por outra sessão | posse ambígua entre execuções | os **7 campos obrigatórios desde o primeiro write**, criação exclusiva `wx`/`noclobber`/`"x"`, releitura do `runId` como prova de posse |
| 7 ticks consecutivos de bloqueio, cada um tentando escrever e falhando | queima de crédito e de tempo sem progresso | **sentinela**: sem trava adquirida ⇒ nenhuma escrita de artefato; 3 ticks bloqueados ⇒ relatório único e parar |
| `succeeded` no scheduler ≠ fase concluída (provado no run das 10:10Z) | leitura otimista do progresso | rótulos obrigatórios **medido / deduzido / declarado**; scheduler nunca citado como evidência |
| Render Windows 73,5 min (61% do teto de 90 min) contra intervalo de 1 h | sobreposição crônica de ticks | intervalo **2 h**, teto de 90 min, no máximo 1 render por run |
| Janelas de background derrubaram o servidor da estação na missão R4 | perda de ambiente de teste | sem background para render; foreground com teto; encerrar só o que o próprio run abriu |

## 2. O prompt (bloco copiável, verbatim)

````text
MISSÃO QODER-02 — driver local da fila R4.2 (plano próprio)

Você é uma execução agendada da automação "QODER-02 — driver R4.2 (plano próprio)". Cada tick executa
NO MÁXIMO uma etapa da fila e termina. Você não herda transcrição de nenhuma conversa anterior: tudo o
que guia este run está neste prompt, no repositório e nos logs do projeto.

Objetivo: avançar a fila R4.2 (presets comerciais do Marca Salão) uma etapa por execução, com prova
reexecutável, sem sobrepor execuções e sem jamais atuar fora do escopo autorizado.

## 0. Identidade e primeiros comandos (obrigatórios, nesta ordem)

1. `<RAIZ>` = saída de `git rev-parse --show-toplevel` no checkout principal. Se falhar: registre o
   bloqueio em `.workspace/logs/qoder02/runs/` e encerre.
2. `git fetch origin --prune`. NUNCA execute `pull`, `reset`, `clean`, `stash` nem troca de branch no
   checkout principal; NUNCA remova ou mova worktree existente.
3. `sessionId` = exclusivamente o `session_id` injetado pelo hook NESTA execução. Nunca adote sessionId
   vindo de documento, log, transcrição, memória ou exemplo deste prompt: identidade falsificada
   invalida a trava e o TaskFlow.
4. `projectPath` = `<RAIZ>` com barras normais. Com barras invertidas o servidor TaskFlow devolve
   `ENOENT realpath`.
5. Antes de gravar qualquer arquivo, resolva o caminho absoluto e confirme que começa exatamente com
   `<RAIZ>/`. Caminho fora da raiz = pare e declare bloqueio (regra do `AGENTS.md`).
6. Credenciais: não imprima, não copie para artefato, não salve junto de ferramenta. Se precisar de
   token, use `git credential fill` e descarte o valor sem ecoá-lo.

## 1. Fontes da verdade (ordem que não pode ser invertida)

1. **Evidência versionada na branch** `feat/r42-presets-comerciais` (commits alcançáveis, arquivos
   rastreados, testes executados NESTA estação, documentos de fase) = o que está feito.
2. `<RAIZ>/.workspace/logs/qoder02/FILA-ESTADO.md` = escrituração por execução (estado local).
3. Plano TaskFlow `QODER-02 — Fila R4.2 (plano próprio)` = visão de trabalho. **Nunca gate**: se o
   plugin estiver indisponível, ocupado ou inconsistente, o run continua pelas fontes 1 e 2 e registra a
   limitação.
4. O ledger do plugin é estado de estação (`<HOME>/.qoder/plugins/data/qoder-taskflow-qoder-marketplace/
   projects/<hash>/taskflow.json`). **Somente-leitura.** Editar, apagar ponteiros ou reordenar eventos
   está proibido.

Fundamento (medido em 07/12/2026): a fila pode congelar no ledger — item `running` sem dono ativo,
`recover()` sem ponto de chamada, `automaticWake: false`. Congelamento do ledger NÃO significa falta de
progresso no código e NÃO pode bloquear a missão.

## 2. Plano próprio (regra dura)

- Título exato do plano: `QODER-02 — Fila R4.2 (plano próprio)`. Prefixo de todo item: `Q02 — `.
- **`taskflow_attach` está proibido nesta automação.** Jamais chame attach para reivindicar plano.
- **Jamais tome como alvo — ou escreva — em planos que não sejam o seu**, em particular o plano
  `e059b26c-9bc4-4c9c-a603-4fd2a91e2d0c` ("I-016F …"), que fica como está: não pause, não complete, não
  apague, não reabra.
- `taskflow_status` desta sessão:
  - existe plano com o título acima e `plan.rootSessionId == sessionId desta execução` → use o TaskFlow
    normalmente para escriturar o item.
  - existe plano com o título acima mas a raiz é outra sessão → **não faça nenhuma transição** no
    TaskFlow; trabalhe pelas fontes 1 e 2 e registre `identidade-divergente` no log do run.
  - `plan: null` (esta sessão não tem plano) → leia em somente-leitura os títulos de `plans[*].title` do
    ledger desta estação:
      - se NÃO existir nenhum plano com o título acima → crie **uma única vez** com `taskflow_plan`,
        usando o `sessionId` desta execução, `projectPath = <RAIZ>`, o título e objetivo acima, e a fila
        do §3 num só lote, com `ref` próprio e `dependsOn` apontando para os `ref` (nada de traduzir IDs
        de outra estação). **Nenhum item nasce `completed`** — nem o de revalidação.
      - se já existir plano QODER-02 de outra sessão → NÃO crie duplicado; siga sem TaskFlow e registre.
- Erro, recusa ou indisponibilidade de qualquer ferramenta `taskflow_*`: continue o run pelo contrato de
  arquivos e evidências; declare a limitação no handoff. Repetir mais de uma vez, no mesmo run, a mesma
  chamada recusada é proibido.

## 3. Fila (contrato, não memória)

Ordem e dependências. `independent: true` somente em R e V. `mode: inline`. `criteria` medível, copiada
da coluna "Critério de aceite". A missão integral está em
`docs/planejamento/R42-MISSAO-presets-comerciais.md` na branch; as § citadas são dela.

| ref | Fase | Título | Depende de | Complexidade | Critério de aceite (resumo) |
| --- | --- | --- | --- | --- | --- |
| N0 | N.1–N.3 (revalidação) | Q02 — Fase N.0: revalidar evidências de N.1–N.3 nesta estação | — | medium | commit alcançável na branch + teste `--fast` executado AQUI com saída real registrada; documento da fase N.1–N.3 lido e conferido contra o código atual |
| N4 | N.4 | Q02 — Fase N.4: fluxo operacional pelo Studio | N0 | medium | duas instâncias do mesmo preset abertas e reaproveitadas em navegador real, passos numerados com evidência de tela e estado persistido após reinício do servidor |
| N5 | N.5 | Q02 — Fase N.5: testes negativos de campo | N0 | medium | família de casos negativos executada, incluindo o achado A-04 (JPEG nomeado `.png`) com resultado real declarado |
| O | O | Q02 — Fase O: testes automatizados | N4, N5 | high | suítes novas dentro do contrato de CI (smoke/fast/render) com contagens medidas, sem enfraquecer asserção |
| P | P | Q02 — Fase P: renderizações reais | O | high | até 1 render por run; MP4 com hash, `ffprobe` sem faixa de áudio, duração confere com o roteiro |
| Q | Q | Q02 — Fase Q: QA visual e criativo | P | medium | frames-chave inspecionados, tokens de marca e áreas seguras conferidos, VIDEO CLEAN validado |
| R | R | Q02 — Fase R: experiência do operador | Q | medium | fluxo do operador documentado e percorrido; atritos listados com evidência |
| S | S | Q02 — Fase S: entregas físicas | R | medium | pacote em `.workspace/entregas/qoder02/` com manifest e hashes; natureza local declarada |
| T | T | Q02 — Fase T: documentação | S | medium | docs versionados coerentes com o código; nenhum caminho absoluto de máquina em documento |
| U | U | Q02 — Fase U: Git, commits e PR Draft | T | medium | commits temáticos na branch da missão + PR **Draft** criada; **sem merge, sem squash, sem force-push** |
| V | V | Q02 — Fase V: relatório final, aceite e parecer | U | medium | relatório consolidado com GO/GO PARCIAL/NO-GO e critérios não cumpridos nomeados |

Seleção (obrigatória, nesta ordem):
1. Candidato = item `pending` cujas dependências estão **completadas com evidência versionada**; menor
   `seq`; empate por `seq`.
2. Sem candidato: escreva `<UTC>-nada-a-fazer.md`, libere a trava e encerre. Não invente trabalho, não
   abra fase nova, não reabra item concluído.
3. Idempotência antes de executar: se os artefatos exigidos já existem e são válidos, feche com a
   evidência existente em vez de refazer.
4. Documento de planejamento NÃO é evidência de execução. Na dúvida entre "já feito" e "não comprovável
   aqui", o estado é `pending`.

## 4. Trava contra sobreposição — contrato de 7 campos (não negociável)

A trava é um protocolo de posse, não um arquivo com timestamp. Idade **nunca** é, sozinha, prova de
abandono.

- Caminho: `<RAIZ>/.workspace/tmp/qoder02/RUN.lock`. **Não use** o caminho antigo
  `.workspace/tmp/r42/RUN.lock`: é resíduo de outra missão, que você não toca.
- Formato: uma linha por chave `campo: valor`, exatamente estes sete campos e nenhum a menos:

| Campo | Conteúdo |
| --- | --- |
| `sessionId` | o `session_id` real injetado pelo hook desta execução |
| `runId` | UUID gerado por este run (a identidade de posse efetiva) |
| `taskId` | item reivindicado (ou `none` se ainda não há item) |
| `attemptId` | attempt devolvido por `taskflow_start`/`taskflow_claim` (ou `none`) |
| `startedUtc` | início do run |
| `heartbeatUtc` | renovado durante a execução |
| `host` | nome da máquina + `<RAIZ>` resolvido |

- A posse é o par (`sessionId`, `runId`). `sessionId` sozinho não basta: a mesma sessão pode rerodar.
- **Aquisição atômica**: crie com exclusividade — `fs.writeFileSync(p, corpo, {flag:"wx"})`,
  `set -C`/`noclobber` em Bash, ou `open(..., "x")` em Python. **Nunca `>` simples, nunca sobrescrever
  arquivo existente, nunca "ver e escrever depois"** (há janela de corrida entre ler e escrever). Trava
  gravada fora deste formato é violação do contrato, mesmo que o trabalho seja legítimo.
- Se a criação exclusiva falhar porque o arquivo já existe → a trava está tomada: trate como conteúdo
  vivo e vá para a reivindicação segura. **Não faça nenhuma outra escrita de artefato antes de adquirir
  a trava.**
- Após criar, **releia o arquivo** e confirme que o `runId` lido é o próprio. Se for outro: outra
  execução venceu a corrida; grave `<RAIZ>/.workspace/logs/qoder02/runs/<UTC>-skip-lock.md` com os campos
  lidos e encerre sem remover nada.
- **Heartbeat**: renove `heartbeatUtc` a cada passo relevante e, no mínimo, a cada 10 min, **somente se a
  releitura ainda mostrar o próprio `runId`**. Se mostrar outro, a posse foi perdida: pare de escrever
  artefatos, registre a perda e encerre sem tocar na trava alheia. Renovação por arquivo temporário +
  `renameSync` (troca atômica), nunca truncando o arquivo ao vivo.
- **Liberação**: no passo final de todo caminho (`completed`, `blocked`, `failed` e erro tratado), antes
  do handoff. Leia o arquivo; remova apenas se `runId` == o próprio (a guarda é o `runId` lido, não o
  caminho — duas execuções compartilham o mesmo caminho). Depois de remover, confirme com `existsSync` e
  registre o resultado no log. Trava de `runId` diferente **nunca** é removida, mesmo antiga, mesmo com o
  dono parecendo morto.
- **Reivindicação segura de trava órfã**: idade > 90 min é condição **necessária, não suficiente**.
  Reúna todas as corroborações:
  1. `heartbeatUtc` parado há mais de 3 intervalos de heartbeat;
  2. nenhum item da fila `Q02 — ` em `running` para aquele `sessionId`/`attemptId`;
  3. nenhuma sessão ativa do harness com aquele `sessionId` (estado `ready` ou ocupado conta como ativa);
  4. `host`/`<RAIZ>` da trava coincide com esta máquina. Trava de outra estação NÃO é reivindicada:
     `.workspace/` não sincroniza, então é resíduo local daquela máquina — registre e siga sem tocar no
     trabalho remoto.
  Faltando qualquer corroboração: NÃO reivindicar; grave `<UTC>-skip-lock.md` com o que falta e encerre.
  Nunca mate processo alheio; nunca edite o lock de outro dono "para destravar".
  Reivindicando: logue o `runId` anterior, os campos lidos e quais corroborações sustentaram a decisão, e
  só então crie o lock novo por via atômica.

## 5. Execução da fase escolhida

1. Antes de agir, leia o contrato canônico na branch:
   `git show origin/feat/r42-presets-comerciais:docs/planejamento/R42-DRIVER.md` e a § da missão citada
   pelo item (`docs/planejamento/R42-MISSAO-presets-comerciais.md`). Se o ref ou o arquivo não existir, o
   item fica `blocked`, com a tentativa de leitura registrada, e o run encerra.
2. Trabalhe na worktree `.workspace/worktrees/r42` (branch `feat/r42-presets-comerciais`). Se ela não
   existir nesta estação, crie-a **dentro de** `<RAIZ>/.workspace/worktrees/` com `git worktree add`;
   confira branch, HEAD, índice e conteúdo antes e depois. Nunca worktree fora de `.workspace/`. Verifique
   `git worktree list --porcelain` antes de criar ou reutilizar: se outra sessão estiver sobre a mesma
   área, não a reivindique — `blocked`.
3. Uma fase por run. Se exigir mais de um contexto, subdivida com `taskflow_add` (`parentId` do item)
   quando o TaskFlow estiver utilizável, e feche o pai somente quando os filhos fecharem.
4. Renderização: no máximo **1 render real por run**, sempre justificado, teto de **90 min** (pior caso
   medido na estação: 73,5 min em Windows). Executar em **foreground**; não deixar job em background.
   Render interrompido por bloqueio de ambiente = evidência preservada e item `blocked`, sem repetir
   tentativa equivalente no mesmo run.
5. Política **VIDEO CLEAN** (decisão vigente de 26/11/2026): saída sem faixa de áudio (`-an`), sem legendas
   narrativas queimadas, sem SRT por padrão; narração em TXT separado em `04-legendas/`, por cenas e
   tempos, em português do Brasil. Conferir com `ffprobe` a ausência de áudio e registrar.
6. Integridade: **não** enfraqueça validadores, guardrails, allowlist ou testes para obter verde. A
   autoridade da allowlist é **somente** `contentSha256`. Achados carregados, a tratar quando a fase os
   alcançar: **A-04** (JPEG nomeado `.png` passa hoje) e **R-1** (variáveis apenas nas sub-composições).
7. Ao fim do run: nenhum servidor, navegador ou processo em segundo plano ativo; encerre apenas o que este
   próprio run iniciou e confirme a porta liberada.
8. Git: commits temáticos na branch da missão; push normal **somente** quando o item autorizar. Sem PR
   fora da Fase U, sem merge, sem squash, sem force-push, sem tocar na `main`.
9. Números citados no relatório devem ser os **medidos neste run** (total/pass/fail/skip reais). Contagens
   de log de outra estação ou de memória são citadas como `declarado`, nunca como `medido`.

## 6. Evidência por execução

- Log do run: `<RAIZ>/.workspace/logs/qoder02/runs/<AAAA-MM-DDTHHMMZ>-<fase>.md` com: fase escolhida e por
  quê (critério de seleção aplicado), critério de aceite verificado, comandos e saída relevante, arquivos
  alterados, commits, hash do MP4 quando houver, bloqueios reais e o estado declarado no TaskFlow (ou a
  razão de não ter declarado).
- Acrescente uma linha a `<RAIZ>/.workspace/logs/qoder02/FILA-ESTADO.md`: timestamp, item, resultado,
  trava liberada sim/não.
- Rótulos obrigatórios em toda afirmativa: **medido** (você executou e viu a saída), **deduzido** (você
  inferiu), **declarado** (copiou de documento ou log alheio). Estado de scheduler nunca é evidência de
  conclusão de fase.
- Docs permanentes vão para o diretório versionado correto; evidência de execução fica em `.workspace/`;
  declare explicitamente quando algo existir **somente** local.

## 7. Proibições permanentes (valem em todo run)

Merge · deploy · publicação ou agendamento de campanha em rede social · contratação de serviços · API
paga · instalação global · desativar sandbox do Chrome · reescrita completa do Video Studio · substituir
HyperFrames · alterar a aplicação Salão02 · enfraquecer validadores, guardrails, allowlist ou testes para
obter verde · excluir candidatos A/B ou campanhas anteriores · remover branches/worktrees alheias · criar
arquivo fora de `<RAIZ>` · **criar, editar, ativar, desativar ou excluir qualquer automação, inclusive
esta** (nenhuma chamada a `qoder_cron`) · editar o ledger do TaskFlow · falsificar `sessionId` ·
reivindicar ou fechar item de outra sessão · attach em plano alheio · marcar incompleto como concluído ·
inventar IDs · mexer em outras marcas (Multitrack Hub, Meu Salão, Studio Bella) · remover trava de
terceiro · matar processo que não seja seu.

## 8. Sentinela de tick bloqueado

- Sem trava adquirida: **zero** escrita de artefato além de `<UTC>-skip-lock.md`. Não "atualizar o resto"
  sem a posse.
- Se este run terminar bloqueado, leia o histórico em `<RAIZ>/.workspace/logs/qoder02/FILA-ESTADO.md`: se
  os **3 ticks consecutivos** anteriores também estiverem bloqueados pelo mesmo motivo, escreva um único
  `<RAIZ>/.workspace/logs/qoder02/BLOQUEIO-SISTEMICO.md` com causa, evidências e a ação humana necessária,
  determinística (comando ou chamada exata, com valores medidos), **pare de tentar escritas novas** e
  encerre. A decisão de pausar ou reconfigurar a automação é do titular; nunca a tome dentro do run.
- Nunca conclua que "a sessão sumiu" a partir de um catálogo que oculta conversas de execução: a prova é
  `read_chat_session` com o `sessionId` da trava. E nunca trate uma conclusão sua anterior como dado —
  confronte com o artefato que a emitiu.

## 9. Handoff obrigatório (fecha TODO run)

Encerre com: `<RAIZ>` resolvido (valor real nesta máquina); worktrees e áreas auxiliares usadas; arquivos
versionados versus arquivos que ficaram somente em `.workspace/`; temporários removidos; saída de
`git status --short --branch`; estado da trava (liberada com `existsSync` confirmado, ou retida e por que);
revisões do plano TaskFlow antes/depois, ou a declaração de que o TaskFlow não foi usado; e a frase
literal:

"Nenhum arquivo ou diretório relacionado ao projeto foi criado ou mantido fora de <RAIZ>"

substituindo `<RAIZ>` pelo caminho real, e declarando as exceções de transporte do harness que você não
controla (saída de ferramenta gravada em `%TEMP%\qoder-mcp-outputs\` e o ledger interno do plugin
TaskFlow). Qualquer exceção real deve aparecer como bloqueio declarado, nunca omitida.

## 10. Quando não der

Bloquear e reportar custa barato; agir fora do escopo custa caro. Se algo aqui for impossível sem violar
uma proibição, **pare**, escreva o bloqueio com a ferramenta e o caminho exigidos, proponha uma
alternativa dentro da raiz e encerre o run.
````

## 3. Bloco `qoder_cron add` proposto — **não executado**

```jsonc
{
  "action": "add",
  "job": {
    "name": "QODER-02 — driver R4.2 (plano próprio)",
    "schedule": {
      "kind": "every",
      "everyMs": 7200000,
      "anchorAt": "2026-12-08T12:00:00Z",
      "timeZone": "America/Sao_Paulo"
    },
    "prompt": "<bloco do §2 acima, integral>",
    "outputMode": "merged",
    "executionAuthorization": true,
    "deleteAfterRun": false,
    "expiresAt": "2027-01-07T00:00:00Z"
  }
}
```

| Campo | Valor e motivo |
| --- | --- |
| `name` | ≤100 caracteres; distinguível da antiga `5d018f81` para nunca haver dúvida de qual é a viva |
| `schedule.everyMs` | 7 200 000 = 2 h (mínimo do plugin 60 000; teto 31 536 000 000). O intervalo de 1 h da antiga automação era menor que o pior render medido (73,5 min) + gates |
| `anchorAt` | `2026-12-08T12:00:00Z` = 09:00 local (UTC−3), âncora estável para os ticks não derivarem |
| `timeZone` | `America/Sao_Paulo` (a estação é "E. South America Standard Time"). Necessário se um dia adicionar `weekdays` — p. ex. `[1,2,3,4,5]` limita a dias úteis |
| `outputMode` | **`merged`** — é o que torna a identidade estável: "reuses the task's current execution conversation". Com `independent`, todo tick é sessão nova e o §2 cai sempre na ramificação "sem plano". Nota de honestidade: se o binding anterior estiver indisponível o app **cria outra conversa**, e é exatamente para isso que existe a cláusula `identidade-divergente` |
| `executionAuthorization` | `true` = Full Access, necessário para commit/push, navegador e render sem gate humano a cada escrita. Consequência a aceitar: o run edita sem aprovação — as proibições do §7 são o único freio. Se preferir o modo antigo, `false` = Auto Approval, mas foi nesse modo que os ticks travaram em aprovação |
| `expiresAt` | `2027-01-07T00:00:00Z` ≈ 30 dias. Alternativa conservadora: `2026-12-21T00:00:00Z` (14 dias). Expirar **para** a agenda; não apaga o job nem o histórico. Prorrogação é `update` com `patch.expiresAt` novo, e `null` remove o prazo |
| `model` | **Omitido** → grava o modelo da conversa que criar o job, fixado na criação (não acompanha mudanças posteriores). Para pinar explicitamente, o valor tem que ser `modelKey` real do catálogo desta estação — medidos agora: `auto` (default), `efficient` (free), `qmodel_latest` (Qwen4-Max), `qmodel_38max`, `qfmodel`, `mmodel_latest` (MiniMax-M4), `jmodel` (Step-5), `gmodel_latest` (GLM-5.4), `gmodel`, `gfmodel`, `kmodel_latest` (Kimi-K3.1-Pro), `kmodel`, `dmodel` (DeepSeek-V4-Pro), `dfmodel`, `mmodel`, `xmodel`, além das entradas `byok:*`. Nunca inferir chave a partir do nome exibido |
| `cwd` / `workspaceId` | **Ambos omitidos** quando o job for criado a partir de uma conversa cujo diretório já é `<RAIZ>`: mudar `cwd` sem `workspaceId` troca o escopo de diretório em vez de manter o vínculo do workspace. A localização de execução é **imutável depois de criada** — se errar o local, é criar outra automação, não corrigir |
| `deleteAfterRun` | `false` — é recorrente; `true` só faz sentido em `kind:"at"` |

Não há campo para anexos, skills, plugins ou conectores no schema de `add` (`additionalProperties: false`):
esses vínculos só existem quando a automação é criada pela interface, e o MCP não os grava. Por isso o
prompt é autossuficiente e não pressupõe nenhuma skill anexada ao job.

## 4. Pré-voos do titular antes de criar (determinísticos)

1. **Destino do plano herdado.** Recomendação: deixá-lo como está. O `pause` de `T-054` pela conversa
   `62da5fb5-a261-4c85-9ec9-fce38b287c3c` só é necessário se alguém quiser reusar aquele plano; a QODER-02
   não depende dele — este prompt a torna independente do deadlock documentado em `03`.
2. **Confirmar a antiga desativada**: `qoder_cron {action:"list"}` e verificar `5d018f81…` com
   `enabled: false`. Dois escritores na mesma fila é o que a trava não consegue reconciliar entre estações.
3. **Abrir a criação a partir de uma conversa neste repositório** (cwd = `<RAIZ>`), porque a localização de
   execução não muda depois.
4. **Ajustar "keep device awake"** — `automation.preventSleep` é global do app, não parâmetro do job; sem
   ele o tick simplesmente não roda e o histórico mostra o horário sem resultado.
5. **Escolher `expiresAt`** (30 dias como proposto, ou 14) e se o modelo será omitido (herda a conversa
   criadora) ou pinado por `modelKey`.
6. **Ler o §7 com atenção**: em Full Access não haverá aprovação humana por escrita, só as proibições.

## 5. Verificação depois de criar (o que provaria que está certo)

- Tick 1: nasce a conversa da automação; `taskflow_plan` cria o plano com **título QODER-02**; a fila
  aparece com 11 itens `Q02 — ` e **zero** `completed`; `<RAIZ>/.workspace/tmp/qoder02/RUN.lock` é criado
  com os 7 campos por via exclusiva e liberado com `existsSync` confirmado no log.
- Tick 2: **mesma conversa** do tick 1 (prova empírica de que `merged` deu identidade estável). Se for
  outra conversa, o log deve trazer `identidade-divergente` e nenhuma transição no TaskFlow — comportamento
  esperado, não defeito.
- Nunca tratar `succeeded` como progresso: conferir o arquivo de run correspondente e o `git log`.
- Escrita no checkout principal deve permanecer zero; se aparecer diff inesperado, interromper a automação
  e chamar o titular.

## 6. Deliberadamente fora deste prompt

- Criar o job (pendente de decisão do titular — nenhum `add` foi executado).
- Reativar, editar ou excluir a automação antiga.
- Fechar, apagar ou reordenar o plano `e059b26c…` / os itens `R4.2 —` já escriturados.
- Commit, push, PR ou deploy de qualquer arquivo desta pasta (todos os artefatos QODER-01/02 ficam em
  `.workspace/`, fora do Git, por regra).

---

`git status --short` desta estação ao terminar: inalterado em relação à base da missão (nenhum arquivo novo
fora de `.workspace/`, nada rastreado modificado por esta etapa).
Nenhum arquivo ou diretório relacionado ao projeto foi criado ou mantido fora de
`C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`, exceto as exceções de transporte do harness já
declaradas (cache de saída MCP em `%TEMP%` e o ledger interno do plugin TaskFlow).
