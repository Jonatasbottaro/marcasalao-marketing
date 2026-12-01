# Checklist de guardrails e VIDEO CLEAN

## Fontes normativas

1. `tenants/<tenant>/frame.md`: frontmatter YAML com tokens, áudio, legendas e narração.
2. `tenants/<tenant>/brand-kit.json`: paleta, tipografia e headerOverlay.
3. `tenants/<tenant>/guardrails.json`: claims, UI proibida e política de áudio.
4. `docs/decisoes/MKT-VIDEO-002-video-clean-narracao-separada.md`: decisão vigente para produções novas.

Não trate a prosa do frame como token nem copie valores de uma campanha antiga sem conferir a fonte.

## Revisão técnica

- [ ] Os três arquivos existem, são UTF-8 e possuem estrutura válida.
- [ ] Paleta e tipografia do frame coincidem com o brand-kit.
- [ ] HeaderOverlay está habilitado e label/badge/cores coincidem.
- [ ] `audio.allowAudioTrack` e `audioPolicy.allowAudioTrack` são `false`.
- [ ] A exportação usa `-an` e o MP4 inspecionado tem zero faixas de áudio.
- [ ] A política clean está ativa, sem faixa reservada para legenda narrativa.
- [ ] O roteiro PT-BR existe em TXT separado, por cena e tempos.
- [ ] Textos gráficos editoriais foram preservados.
- [ ] Nenhum claim ou elemento de UI proibido aparece no pedido ou no HTML visível.
- [ ] `hyperframes lint`, `hyperframes check` e a revisão de motion passaram.

## Revisão humana obrigatória

- [ ] Conferir snapshots em início, meio e fim de cada cena.
- [ ] Verificar contraste, legibilidade, crop, áreas seguras e continuidade do motion.
- [ ] Confirmar que não há legenda narrativa queimada.
- [ ] Registrar revisor, data e resultado da revisão visual/editorial.
- [ ] Registrar aprovação comercial separadamente; um gate técnico não a substitui.

## Bloqueios

Corrija a fonte e execute o script novamente diante de token divergente, claim proibido, áudio habilitado ou política clean desativada. Não edite o guardrail para contornar uma peça reprovada.
