# 66 — Divergência entre a vigia antiga e a medição direta da CI da PR #62

Registrado em 09/12/2026 05:58Z. Somente leitura do remoto; nenhuma publicação.

## Observação (o que chegou)

Duas notificações do Monitor `b5pwd97r9`, intitulado *"Transições de check-runs da PR #62
(head f2b393a9)"*, chegaram com este conteúdo:

1. `checks=7 | CodeRabbit=completed/skipped ; ubuntu · HyperFrames=completed/cancelled ;
   ubuntu · render real=in_progress ×2 ; windows · HyperFrames=completed/cancelled ;
   windows · render real=completed/success ×1 + in_progress ×1`
2. idem, com `windows · render real=completed/success` **duas vezes**.

Se lidas ao pé da letra, essas linhas diriam que o HyperFrames falhou na head viva e que o
`render real` do Windows já terminou — o que mudaria o gate M09 em ambas as direções.

## Medição direta (o que é fato)

`mede_ci_crua_pr62.py` (esta estação, 05:57Z) leu o endpoint bruto
`/commits/cc8dc7ae…/check-runs` e gravou `65-CI-HEAD-PR62-COM-ID.json`. Os 7 runs retornados
têm **todos** `head_sha = cc8dc7ae0`; nenhum está `cancelled`; nenhum `render real` concluído:

| nome | status | conclusão | início |
| --- | --- | --- | --- |
| CodeRabbit | completed | skipped | 04:40:33 |
| ubuntu-latest · HyperFrames 0.9.103 | completed | success | 04:59:41 |
| windows-latest · HyperFrames 0.9.103 | completed | success | 04:58:40 |
| ubuntu-latest · render real (id 148051723059) | in_progress | – | 05:21:40 |
| ubuntu-latest · render real (id 148051746115) | in_progress | – | 05:15:26 |
| windows-latest · render real (id 148051722719) | in_progress | – | 05:11:48 |
| windows-latest · render real (id 148051745853) | in_progress | – | 05:15:21 |

Agregado por nome (maior id): 5 nomes, 2 em andamento, 0 concluídos não-OK → **M09
BLOQUEADO** exatamente como medido antes (`50-PR62-POR-SHA.json`).

## Causa (inferência sustentada, com a prova do processo)

O vigia que emitiu as linhas era um processo Python **órfão**: PID 9436,
`C:\Python315\python.exe .workspace/tmp/mktbackup/vigia_pr62.py`, criado às 04:28Z — **antes**
de a branch avançar para `cc8dc7ae`. O Python não relê o arquivo em execução, então o processo
carregou o `HEAD_SHA` que estava no script naquele momento: `f2b393a9`, ponta anterior da mesma
branch. A confidencialidade da hipótese vem da aritmética: na head superada os runs são
CodeRabbit skipped + 2 HyperFrames `cancelled` (cancelados pelo push seguinte) + 2 `render real`
ubuntu zombie `in_progress` + 2 `render real` windows `completed/success` = exatamente os 7
elementos notificados, na ordem exata do `sorted()` do script.

Ou seja: as notificações eram **dados reais de um commit superado**, não da head da PR. Não foi
injeção nem fabricação — foi um vigia mal mirado que sobreviveu à própria sessão.

## Ação

- PID 9436 finalizado (`taskkill //PID 9436 //F`, sucesso confirmado). A tarefa do Monitor
  fechou como `failed` — o *leader* do Bash já havia saído, e por isso o `TaskStop` não
  conseguiu assumir a posse; a finalização direta do PID foi necessária.
- O vigia correto continua ativo: loop `bash` (PID 8672) executando
  `vigia_pr62_por_sha.py` a cada 180 s, que filtra por `head_sha == cc8dc7ae…`, agrupa pelo
  maior `id` por nome e só escreve em transição. `vigia-pr62-estado.txt` bate com a medição
  direta de 05:56Z.
- Nenhuma decisão de merge foi tomada com base nas notificações descartadas.

## Consequência para a missão

Nada muda: **M09 continua BLOQUEADO** até os dois `render real` da head viva concluírem. Os
teto observados para essa suíte nesta estação são 73,5–75,3 min (memory
`i014-astryx-console-location-pr52`), com começo às 05:11–05:21Z, então o horizonte esperado é
~06:25–06:45Z. A ordem fechada (merge → evidências 3 → fechamento → PR #63 → bundle 3 → cadeia
→ pacote) permanece.
