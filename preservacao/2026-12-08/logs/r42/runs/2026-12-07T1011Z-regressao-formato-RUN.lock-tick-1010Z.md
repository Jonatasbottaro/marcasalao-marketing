## Regressão de formato do `RUN.lock` no tick de 10:10Z (sessão `80fbf08c…`)

Sessão vigia `6dc80e5d-2e38-8666-bdf1-fe3a54abf888`. Somente-leitura: li a trava, não escrevi, não removi,
não reivindiquei item, não toquei em processo alheio.

### O que mudou

`<RAIZ>/.workspace/tmp/r42/RUN.lock`, 146 bytes, mtime 10:10:34Z (medido às 10:10:47Z, 10:10:5xZ e 10:11:0xZ —
conteúdo estável em três amostras, `grep -c '^runId='` = 0 nas três):

```
sessionId=80fbf08c-4bea-421a-92fe-9a5ae0fafe39
taskId=(none yet)
claimed_at=2026-12-07T10:10:34Z
note=claim de run agendado; lock anterior ABSENT
```

Campos presentes: `sessionId`, `taskId`, `claimed_at`, `note`. **Ausentes os cinco campos que o contrato exige
como identidade e cronometragem da posse**: `runId`, `attemptId`, `startedUtc`, `heartbeatUtc`, `host`. Não há
sidecar `RUN.runid` neste run (a lista de `tmp/r42` mostra só o `RUN.lock` novo; `grep -rln 80fbf08c` casa só o
próprio lock e os dois arquivos de assinatura do meu watcher).

Comparação com os ticks do mesmo dia, todos com o formato completo:

| tick | campos gravados |
|---|---|
| 06:16Z | `sessionId` `runId` `taskId` `attemptId` `startedUtc` (com ms) `heartbeatUtc` `host` |
| 07:10Z | idem, `startedUtc=2026-12-07T07:14:11.512Z` |
| 08:10Z | idem, `startedUtc=2026-12-07T08:10Z` (sem ms) |
| 09:10Z | idem, `startedUtc=2026-12-07T09:10:18Z`, `taskId=(none yet)` |
| 10:10Z | **só** `sessionId`, `taskId`, `claimed_at`, `note` |

### Por que isso é uma trava mais fraca, não só um detalhe de escrita

- O contrato diz textualmente que "`sessionId` sozinho não identifica a posse: a mesma sessão pode rerodar. A
  posse é o par (`sessionId`, `runId`)". Sem `runId`, a identidade da posse deste run é apenas a sessão, que é
  justamente o que o contrato declara insuficiente.
- A liberação condicional ("remover só se o `runId` for o meu") não tem com o que comparar. Se o run remover a
  chave por conta própria, está removendo por suposição; se outro run criar a dele nesse intervalo, o primeiro
  apaga a trava alheia.
- Sem `heartbeatUtc` (e com um `claimed_at` estático), o teto de 10 min do heartbeat não é medível neste tick —
  nem por mim, nem por um reivindicador de órfão. Os desvios de heartbeat que registrei nas fases K e M ao menos
  tinham campo para medir.
- Um concorrente que aplique a regra de reivindicação por idade não tem `startedUtc` nem `host`; a única data
  disponível (`claimed_at`) usa outro nome de campo, então leitoras fiéis ao contrato veem o lock como malformado.
- Efeito colateral observado nas minhas ferramentas: o watcher emitiu `run=?/sess=80fbf08c` porque o campo não
  existe — qualquer grep ou script que compare `runId=` entre ticks quebra aqui.

### O que eu não afirmo

Não sei se o run das 10:10Z vai liberar a trava, nem como. A medição desta nota é o conteúdo do arquivo em três
amostras entre 10:10:47Z e 10:11:08Z. Se o log do run declarar liberação, a forma como ela foi feita (por
`sessionId`, por caminho fixo, ou incondicional) precisa aparecer na evidência — é a única parte do protocolo de
posse que ainda dá para auditar neste tick.

### Providura sugerida ao titular (não executada por mim)

Reler o §Trava contra sobreposição do contrato antes do próximo tick e fazer o run reescrever o lock no formato
de sete campos, com `runId` próprio, `startedUtc`/`heartbeatUtc` renovável e `host`. Alternativa mínima: gravar
`RUN.lock` com o runId e, na saída, ler e comparar antes de remover. Não alterei a trava nem o contrato.

## Correção e desfecho (medição às 10:13:47Z)

O próprio run das 10:10Z corrigiu a gravação no meio da execução. `RUN.lock` reescrito às
**10:13:11.638Z**, 449 bytes, com os sete campos do contrato:

```
sessionId=80fbf08c-4bea-421a-92fe-9a5ae0fafe39
runId=09c37f79-6ec2-467a-b3bd-9c3be8054013
taskId=(none - attach recusado, nenhum item reivindicado)
attemptId=(none - taskflow_start nao chamado)
startedUtc=2026-12-07T10:13:11.638Z
heartbeatUtc=2026-12-07T10:13:11.638Z
host=Escritorio | C:/Users/Usuario/Documents/GitHub/marcasalao-marketing
note=correcao do formato (grava inicial 10:10:34Z usou > e omitiu runId/host; ver nota do watcher 6dc80e5d)
```

Portanto: (i) a posse voltou a ter `runId`, e a liberação condicional volta a ser auditável; (ii) a causa da
omissão está confessada na própria trava — a gravação inicial usou redirecionamento `>` em shell em vez da
criação exclusiva; (iii) o run leu esta nota e citou a sessão vigia no campo `note`, que é aditivo e não
conflita com o schema.

O que **permanece** como defeito real, e é mais específico do que eu escrevi acima: por ~2min37s a trava foi
"criada" com `>`, que trunca e aceita sobrescrita. A exigência do contrato não é só o conteúdo dos campos, é a
**criação exclusiva** (`wx`) como primitiva de exclusão mútua. Nesse intervalo, um segundo run concorrente teria
conseguido reescrever o mesmo arquivo sem nenhum erro, e os dois seguiriam achando-se donos. A janela foi
fechada por sorte de execução, não pelo protocolo. A correção durável continua sendo do titular: instruir o
prompt/contrato a criar `RUN.lock` com `fs.writeFileSync(..., {flag:'wx'})` (ou `set -C`/`noclobber` se shell)
antes de qualquer escrita de campos, e só depois preencher `runId`.

## Fechamento (10:14:31Z)

O run documentou o incidente no próprio log (`runs/2026-12-07T1010Z-bloqueio-continuidade-5o-tick.md`, escrito
às 10:13Z), citou esta nota por sessão e por arquivo, e a correção superou a sugestão: gerou `runId` novo,
escreveu os sete campos num temporário com `{flag:"wx"}` e trocou com `renameSync` — substituição atômica, que
nunca deixa o arquivo com campos parciais à vista de um leitor concorrente. A liberação foi declarada
condicional ao `runId` lido (`09c37f79…`) e a trava desapareceu do disco às 10:14:25Z/10:14:38Z na minha
medição: **quarta liberação consecutiva corroborada por leitura externa**. Posse total ~3min50s; o heartbeat
nominal de 10:13:11.638Z ficou dentro do teto de 10 min.

Fato novo do log que conferi eu mesmo: o `planSessionId` fixo do prompt (`3bcd1d6a…`) resolve hoje numa
conversa **viva** — `runtimeState: ready`, `revision 1041`, título `Diagnóstico Chrome HyperFrames`. O run a
chama de "não relacionada", e isso é impreciso: o último turno dela é "Adiciona no
`docs/planejamento/R42-DRIVER.md` a lista dos 22 itens com dependências para re-semeary a fila em outra
estação", ou seja, é conversa da própria missão R4.2 com título de outro assunto. Importa para a rota 3 de
recuperação: trocar um identificador obsoleto no prompt não é mexer nessa conversa, e o `attach` nela já foi
medido como `forbidden` — não há ganho em insistir por ali.
