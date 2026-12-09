# Verificação da liberação do RUN.lock da Fase I (T-049) — 07/12/2026, 01:27Z

Registro solicitado pelo titular: verificação efetiva da liberação da trava da run `faaee3fc`
(sessão `6e11acd0`), sem intervenção manual, com resultado fiel ao disco. Observação somente
leitura; nenhum arquivo do worktree foi tocado.

## Fatos observados (horários UTC)

| Momento | Observação |
| --- | --- |
| 00:11:53Z | último `heartbeatUtc` gravado na trava da Fase I (`runId=faaee3fc`, `taskId=T-049`) |
| 00:52:57Z | run log `2026-12-07T0010Z-T-049-I.md` escrito, declarando liberação "no fim" |
| 00:54:54Z | commit final da Fase I (`070e478`) e push |
| 00:59:29Z | trava da Fase I **ainda presente** em disco (mtime 00:11:53Z); ledger do T-049 já `completed` |
| 01:10:26Z | trava da Fase I **ausente**; nova trava criada para `T-050` (`runId=d985135b`, sessão `d9ace776`) |

## Leitura correta

1. A trava foi de fato liberada — a nova aquisição só foi possível porque o arquivo não existia
   (criação exclusiva). Não houve remoção manual por esta sessão.
2. A liberação foi **tardia**, entre 00:59:29Z e 01:10:26Z, depois de o run ter escrito o log e
   fechado o item no TaskFlow. O log da fase descreve a intenção ("liberada no fim") antes do
   disco confirmar; não foi declaração falsa, foi declaração antecipada.
3. Não foi reivindicação por idade: no instante da nova aquisição a trava antiga tinha 58 min 33 s
   desde o heartbeat (00:11:53Z → 01:10:26Z), abaixo dos 90 min exigidos; a reivindicação segura
   estava proibida. Logo, a trava antiga foi removida pelo próprio dono (ou a condição teria sido
   violada pela run seguinte; sem evidência em contrário no log da Fase J, que ainda não existe).
4. Achado operacional para o driver: o run deve registrar no log o **resultado real** da
   liberação (sucesso/erro e horário), não a intenção. Nenhuma mudança foi feita no contrato por
   esta verificação.

## Conclusão

O mecanismo de trava funcionou: nenhuma run concorrente avançou junto, a Fase I fechou íntegra e a
Fase J começou somente após a liberação. O resíduo observado às 00:59Z era transitório.

- Host: Escritorio · `<RAIZ>` = `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`.
- Sessão desta verificação: `6dc80e5d-2e38-8666-bdf1-fe3a54abf888`.
- Nenhum arquivo criado fora de `<RAIZ>`; este registro é evidência local de estação em `.workspace/`.

## Fechamento às 01:45Z — a liberação efetiva da Fase J (T-050)

A verificação pedida pelo titular cobria o resultado real da liberação, não a presunção. Ele
chegou 18 minutos depois desta primeira redação, com a Fase J fechando por si:

| Momento (UTC) | Observação | Fonte |
| --- | --- | --- |
| 01:44:49.107Z | `T-050` `completed` na ledger | ledger de estação |
| 01:44:57.326Z | **liberação real**: `fs.existsSync(RUN.lock) === false`, registrada pelo próprio run | `runs/2026-12-07T0110Z-T-050-J.md` |
| 01:45:12.759Z | observação independente desta sessão: `LOCK -> ABSENT` e `T-050 -> completed` | monitor `b89udtkt4` |
| 01:45:28Z | worktree limpa em `17e04f9`, branch em dia com `origin`, sem `ahead`/`behind` | `git status --short --branch` |
| 01:46:38.897Z | esta sessão adquiriu a trava por **criação exclusiva** (`wx`) para o passe de correções | `RUN.lock` `runId=ba87d536` |

Ou seja: os dois runs consecutivos (I e J) liberaram a trava pelo caminho normal, sem reivindicação
por idade, sem remoção manual e sem processo alheio interrompido. O ponto que a Fase I teve de
tardio (00:59Z→01:10Z) não se repetiu na Fase J, que gravou o horário efetivo no log — exatamente o
achado operacional sugerido no item 4 acima.

## Achado de disciplina: intervalo de heartbeat acima do contrato

A Fase J registrou heartbeats às 01:11:35.539Z, 01:33:56.614Z e 01:44:16.971Z. Entre o primeiro e o
segundo há **22 min 21 s**, acima do teto de 10 min do contrato (`R42-DRIVER.md`, seção da trava).
Nesta sessão o efeito foi concreto: às 01:32:36Z li `heartbeatUtc=2026-12-07T01:11:35.539Z` com
arquivos da fase sendo escritos em 01:27–01:32Z, o que exigiu conferir idade (21 min < 90 min) e
evidência de vida (mtime dos arquivos) antes de qualquer hipótese de abandono — a conclusão correta
só foi possível porque as outras condições da reivindicação também não fechavam.

Classificação: **desvio de disciplina, não defeito de segurança**. A trava continuou exclusiva, o
run estava vivo, nada foi reclaimado. Sugestão para o driver (não aplicada aqui, porque o contrato é
artefato do titular): renovar o heartbeat na borda de cada gate longo (suíte completa, build), não
somente entre passos curtos — foi justamente durante o `npm test` de 1137 testes que o intervalo
estourou.

## Segunda ocorrência (Fase K, 07/12 02:27Z) — o desvio é padrão, não caso isolado

Medição somente-leitura desta sessão (`6dc80e5d-…`) durante o run da Fase K (`sessionId=62c943b3-…`,
`runId=656ab5ea-…`, `taskId=T-051`, `attemptId=d4eed6eb-…`):

| Campo | Valor (UTC) |
| --- | --- |
| `startedUtc` da trava | 2026-12-07T02:10:28.462Z |
| último `heartbeatUtc` | 2026-12-07T02:11:09.391Z |
| observação desta sessão | 2026-12-07T02:27:17.178Z |
| intervalo congelado | **16 min 08 s** (teto do contrato: 10 min) |
| prova de vida concorrente | `tools/studio_presets.py` com 46 000 bytes e mtime 02:25:51.528Z — **86 s antes** da observação |

Mesma classificação da Fase J: **desvio de disciplina, não defeito de segurança**. A trava seguiu
exclusiva, o run estava escrevendo, e nenhuma reivindicação foi sequer aventada: idade 16 min < 90 min
e as outras três corroborações não fechavam. Esta sessão não tocou o `RUN.lock` de outra sessão.

Refinamento que a segunda ocorrência obriga: o gatilho **não é só "gate longo de teste"**. Na Fase J o
intervalo estourou durante o `npm test`; na Fase K estourou enquanto o run **escrevia um módulo novo**
(44–46 KB em poucos minutos), sem nenhum gate rodando. Ou seja, qualquer passo que ocupe mais de 10
min sem chamada de ferramenta renova nada. Para o contrato (decisão do titular, não apliquei): renovar
o heartbeat por **limitação de tempo**, não por fronteira de passo — regravar sempre que
`agora − heartbeatUtc > 5 min` independentemente do que o run estiver fazendo, o que torna o heartbeat
um atestado de vida real e não um subproduto do andamento dos gates. Até que isso exista, quem
observa precisa continuar conferindo mtime de arquivos antes de qualquer hipótese de abandono, como se
fez aqui e na Fase J.

## Fechamento da Fase K (07/12 03:11Z) — o log da própria run confirma e amplia o desvio

O run log `2026-12-07T0210Z-T-051-K.md` (linhas 6–8) trouxe os números do próprio driver, e eles são
piores do que a minha amostra de 16 min: aquisição às **02:10:28.462Z**, primeiro heartbeat gravado às
**02:11:09.391Z**, renovações seguintes apenas às **02:33:01.536Z** e **03:07:50.385Z** — intervalos de
**21 min 52 s** e **34 min 49 s**, contra o teto de 10 min do contrato. Ou seja, **dois** estouros
dentro de uma mesma fase; o que observei às 02:27Z era o primeiro deles em curso.

A liberação em si voltou a ser registrada **sem horário**: a linha 100 do log diz apenas "Trava
`RUN.lock` liberada por esta run (dono verificado pelo `runId` antes de apagar)". O horário efetivo
veio de fora: log escrito às 03:09:07.705Z, `lock=T-051` ainda presente às 03:08:53Z e `lock=ABSENT`
às 03:10:23Z, com trava nova de `T-052` (`runId=c0d770ab…`, sessão `9b475a48…`) às 03:11:53Z. Janela
de liberação de ~90 s, sem reivindicação por idade e sem remoção manual — o mecanismo de exclusividade
continuou correto; o que falta é disciplina de registro (horário gravado) e de renovação.

Nada nesta seção foi intervenção: nenhuma trava alheia foi tocada, e a Fase L não foi atrasada por
esta verificação.



