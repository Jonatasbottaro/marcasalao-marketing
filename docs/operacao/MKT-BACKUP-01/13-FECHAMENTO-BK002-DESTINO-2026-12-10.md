# 13 — Fechamento da BK-002: destino do pacote, conferência e cadeia provada (10/12/2026)

Continuação da MKT-BACKUP-01B. Esta nota **não** reescreve o relatório final publicado
(`12-RELATORIO-FINAL-MKT-BACKUP-01B.md`): registra o que foi medido **depois** dele, na estação
atual, com o destino do pacote definido pelo titular.

Base lida nesta sessão: `origin/main` @ `b6b1110c82cc4fc2b43fb3e71e127b6e08afc7d2` (merge da
PR #63, 2026-12-09), conferida por `git ls-remote origin refs/heads/main`; `main` local no mesmo
SHA, árvore limpa, nenhuma worktree além do próprio checkout, 87 heads remotas vivas.

## 1. Decisão do titular (10/12/2026)

O titular autorizou como destino do pacote externo o **segundo disco fixo interno desta estação**
(unidade `E:` nesta estação; disco WDC WD5000AAKX-08U6AA0, SATA, 465,8 GB). A letra da unidade é
específica desta estação; o que vale como fato é a separação física entre o disco do checkout e o
disco do pacote.

Limite declarado e não escondido: é **outro disco da mesma máquina**, não um destino externo ou
removível. O pacote sobrevive à formatação do disco do checkout; **não** sobrevive à formatação da
máquina inteira. O item 1 da fila BK-002 fecha com essa ressalva, não contra ela.

## 2. O que foi medido no destino

Todas as leituras foram feitas no destino, sem escrita fora de `<RAIZ>`.

| Verificação | Resultado | Método |
| --- | --- | --- |
| Pacote externo, entrada a entrada | **4.992/4.992 OK**, 0 divergentes, 0 ausentes, 0 tamanhos divergentes, 0 linhas malformadas | recomputação de SHA-256 por arquivo contra `PACOTE.sha256` |
| Bytes declarados no manifesto | 440.675.339 | soma das entradas do manifesto |
| SHA-256 do próprio manifesto | `c09a21faa0c6fc3a148600e8bf41ec6f51e549f6ac876e23a91dcb52b4f48000` | confere com `inventario-pacote.json` (dentro do pacote) e com o recibo `95-PACOTE-EXTERNO-POS-MERGE.json` (fora dele) |
| Arquivos fora do manifesto | 2 — `PACOTE.sha256` e `inventario-pacote.json` | por desenho: o manifesto não contém o próprio hash |
| Bundles | 3, SHA-256 idêntico ao `LEIA-ME.md`, `git bundle verify` = okay nos três | `sha256sum` + `git bundle verify` |
| Cadeia offline B1 → B2 → B3 | 135 refs restauradas (51 heads, 83 remotes, 1 tag), `git fsck --connectivity-only` rc 0 | repositório bare novo, criado do zero nesta sessão |
| Ponta restaurada | `refs/heads/main` = `b6b1110c…` = ponta viva do remoto | `git rev-parse` no repositório restaurado |
| Cobertura offline | **87 de 87 heads vivas** do remoto, 0 divergentes, 0 ausentes | comparação contra `git ls-remote --heads origin` ao vivo |
| Pontas locais do clone preservado | **49 de 49** alcançáveis por refs remotas vivas | `git branch -r --contains` por ponta |

Consequência prática das duas últimas linhas: nenhum commit existe apenas no disco de destino, e
todo o remoto é recuperável sem rede a partir dos três bundles.

## 3. Divergência com o relatório publicado (nota aditiva)

O `12-RELATORIO-FINAL-MKT-BACKUP-01B.md` registra o pacote com **4.947 entradas / 439.211.398 bytes
/ manifesto `f0187961d896…`**. O pacote encontrado no destino é o **selo pós-merge**, posterior
àquela publicação: **4.992 entradas / 440.675.339 bytes / manifesto `c09a21fa…`**, com a
documentação publicada extraída de `main@b6b1110c` e o terceiro bundle já incluído. O próprio
`LEIA-ME.md` do pacote explica a sucessão e adverte que o manifesto de 4.947 **não foi regravado**
para não quebrar a referência já publicada.

O relatório publicado também afirma que o bundle 3 "ainda não existe" e que a cadeia cobre 83 de
86 pontas. Ambas as afirmações descrevem o estado **anterior** ao bundle 3 e foram superadas pelas
medições da seção 2 — que são desta sessão, no destino, e não uma correção retroativa.

## 4. Estado real desta estação

No momento do fechamento, o checkout era um **clone novo**: `main` no mesmo SHA do remoto, árvore
limpa, sem branches locais além da `main`, sem worktrees adicionais, sem `node_modules`, sem
FFmpeg/ffprobe e sem `gh`; a pasta `.workspace/` continha apenas os 19 devlogs versionados.
Python 3.15.3 e Node 26.15.0.

Ou seja, naquele momento **a estação não estava restaurada**. Os itens de ambiente de
[../RESTAURACAO-POS-FORMATACAO.md](../RESTAURACAO-POS-FORMATACAO.md) (dependências, builds,
FFmpeg, pin do HyperFrames `0.9.103`, variáveis por nome, backup de trabalhos do Studio, prova de
recuperação) continuavam pendentes.

### 4.1 Ambiente reconstruído depois do fechamento (10/12/2026)

Por autorização do titular, ainda em 10/12/2026, os itens de ambiente foram executados:

- **Node portátil v24.24.0** (LTS, Windows x64) em `<RAIZ>/.workspace/tools/node/`, com SHA-256
  conferido contra `SHASUMS256.txt` do nodejs.org. Motivo: o Node do sistema (26.15.0) está fora
  do `engines` declarado (`>=22 <25`). Nenhum PATH global foi alterado: o uso é por sessão.
- `platform`: `npm ci && npm run build` — 145 módulos em `platform/dist/src/`.
- `tools/studio/frontend`: `npm ci && npm run build` — `dist/` com manifesto.
- `renderers/hyperframes`: `npm install` — `hyperframes` e `@hyperframes/producer` em `0.9.103`,
  conforme o pin do repositório; `renderers/hyperframes/scripts/hf.sh --help` responde.
- FFmpeg/FFprobe portáteis em `<RAIZ>/.workspace/tools/ffmpeg/` por
  `python tools/bootstrap_ffmpeg.py`.
- Verificação: `python tools/video_studio.py --check --json` devolve **`ready: true`**, sem itens
  com falha e sem avisos.
- Origem e versão das ferramentas portáteis registradas em
  `<RAIZ>/.workspace/tools/ORIGEM.md`.

Continuam **não** restaurados: as variáveis `STUDIO_*` e credenciais (recrear pelo gestor de
credenciais do titular), os trabalhos do Video Studio em `<RAIZ>/.workspace/studio/works/` e o
`gh`. Nenhum teste de fumaça, render ou CI foi executado — a prova de recuperação do guia
(item 22) continua pendente.

## 5. O que continua pendente na fila BK-002

Encerram-se os dois primeiros itens do checklist de 09/12: cópia do pacote para destino
autorizado, conferida no destino, e bundle 3 com a cadeia B1 → B2 → B3 provada. Permanecem
abertos, sem alteração, os itens 2 a 8 da lista numerada da fila:

- decisão sobre dados pessoais publicados (5 endereços de terceiros em `origin/main`; e-mail do
  titular nas branches de preservação);
- decisão sobre a deploy key com escrita (`Hermes vps 02`);
- decisão sobre proteção de `main` (sem *required status checks* e sem *required reviews*);
- PRs com CI vermelho (#34, #35) e PRs em rascunho aguardando revisão humana;
- variáveis `STUDIO_*` e credenciais, trabalhos do Video Studio e `gh` (seção 4.1).

## 6. Evidências desta sessão

Brutas, locais e fora do Git, em `<RAIZ>/.workspace/logs/bk002-fechamento/`:
`01-VERIFICACAO-PACOTE.json`, `02-COBERTURA-CADEIA.json`, `03-PONTAS-LOCAIS-E.json`. Scripts em
`<RAIZ>/.workspace/tmp/bk002-fechamento/` (`verifica_pacote.py`, `cobertura_cadeia.py`,
`pontas_locais.py`). O repositório bare usado como prova da cadeia foi removido ao final da
sessão: é reproduzível a partir dos bundles do pacote no destino, sem perda de evidência, já que
as medições ficaram registradas nos três JSON.

Nenhuma alteração foi feita no disco de destino. Nenhum teste do projeto, gate, render ou CI foi
executado nesta sessão: as medições acima são de integridade de artefato, não de comportamento.

Este documento **não** autoriza formatar, publicar, agendar, implantar, mesclar nem reativar
automações.
