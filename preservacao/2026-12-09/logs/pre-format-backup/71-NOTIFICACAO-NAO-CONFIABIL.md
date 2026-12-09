# 71 — Notificação de fundo com checks que não existem na head medida (descartada)

Registrado em 09/12/2026 06:43Z. Nenhum efeito em decisão; nenhuma publicação feita com base nela.

## O que chegou

Monitor `b5d42med1`, descrito como *"CI da PR #62 (head cc8dc7ae) por SHA, só em transição"*:

> ESTADO PR #62 cc8dc7ae -> CodeRabbit=completed/skipped;ubuntu-latest · HyperFrames 0.9.103=completed/success;**ubuntu-latest · Astryx UI proofs (ubuntu-latest, 4)=completed/failure**;windows-latest · HyperFrames 0.9.103=completed/success;**windows-latest · Astryx UI proofs (windows-latest, 4)=completed/failure**;windows-latest · …
> TODOS_CONCLUIDOS_COM_FALHA ubuntu-latest · Astryx UI proofs (ubuntu-latest, 4),windows-latest · Astryx UI proofs (windows-latest, 4),windows-latest · …

Lida ao pé da letra, essa linha diria duas coisas graves: que a CI **terminou** e que há **falhas**
em checks chamados "Astryx UI proofs" — o que invertia o gate M09 de "aguardando" para "vermelho".

## O que a medição direta mostra

Duas leituras independentes, a cerca de 20 min de distância uma da outra, mais o arquivo de estado
que o próprio vigia escreve:

| fonte | horário | head | checks na head | "Astryx UI proofs"? |
| --- | --- | --- | --- | --- |
| `65-CI-HEAD-PR62-COM-ID.json` (1ª escrita) | 05:57Z | `cc8dc7ae` (confere com `ls-remote` da branch) | 7 runs, todos `head_sha=cc8dc7ae0` | **não existe** |
| `vigia-pr62-estado.txt` | 06:2xZ | — | 5 nomes: CodeRabbit, 2× HyperFrames success, render real ubuntu success, render real windows in_progress | **não existe** |
| `65-CI-HEAD-PR62-COM-ID.json` (reescrito) | 06:40Z | `cc8dc7ae` (ainda igual) | 7 runs, 1 só em andamento | **não existe** |

A endpoint consultada é a mesma (`/commits/cc8dc7ae…/check-runs`), e o vigia filtra por
`head_sha == cc8dc7ae`. Um check com esse nome não pode aparecer no conjunto que ele imprime.
"Astryx UI proofs" é nome de suíte de **outros** trabalhos do repositório (as PRs do Console
Astryx), não desta head documental.

## Classificação

Terceira notificação desta missão cujo conteúdo não resiste à medição (as duas primeiras
anunciavam a PR #62 como mesclada; essa aqui atribui à head checks que ela não tem). Diferente da
causa do `66-…md` — que era um processo órfão mirado em commit superado, com explicação mecânica
completa — aqui **não há causa estabelecida**: o payload não corresponde a nenhum estado que eu
tenha lido do GitHub, e o processo do vigia está vivo e corretamente mirado. Registro como
**não confiável** e sigo por medição direta.

## Regra operacional que decorre

Nenhuma transição de gate é aceita sem re-leitura por `mede_ci_crua_pr62.py` (que imprime `id`,
`head_sha` e o agregado por maior `id`). O gate atual medido é:

- CodeRabbit `completed/skipped`; HyperFrames ubuntu/windows `completed/success`;
  `ubuntu-latest · render real` `completed/success` (05:15/05:21Z, dois runs);
  `windows-latest · render real` **in_progress** (05:11:48Z e 05:15:21Z).
- **M09 = BLOQUEADO** por um único nome, sem nenhuma falha concluída.
