# Studio restante — preservacao de 09/12/2026

Este diretorio complementa `preservacao/2026-12-08/studio/` (captura de 08/12/2026).

Motivo: a auditoria de 09/12/2026 mediu que 19 bases locais de `.workspace/studio`
(worktrees de tarefa) e 1 arquivo do checkout principal nao estavam publicados.
Total publicado aqui: 6227 arquivos.

`MANIFESTO.sha256` registra o sha256 e o tamanho dos bytes **efetivamente publicados**
(blobs do Git, apos normalizacao de fim de linha do Git).
`MANIFESTO-LOCAL.sha256` registra o sha256 e o tamanho dos bytes **originais do disco**
no momento da captura. As diferencas entre os dois manifestos sao apenas caracteres CR
removidos pelo Git em arquivos de texto; nenhum conteudo difere.

Bases incluidas: f00, hf001, hf004, hf005, hf006, i001, i005, i006-post48, i006-rec41, i008-stack, i009-tree, i010-main, i011-s47, i041-tree, ns001v2, op24, r4, r41 e o arquivo extra do checkout principal.

Restauracao: sobrepor `studio-restante/<base>/` sobre `.workspace/studio/<base>/` da
estacao reconstruida. Nenhum arquivo aqui e rastreado pelo Git do projeto; sao dados
de trabalho do Video Studio preservados por copia.
