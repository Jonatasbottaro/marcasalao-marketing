# Diagnostico P0-P3 - Operacao Resultado 23

## P0 — Impede uso basico
Nenhum. O Studio abre, salva, reabre, exporta e gera ZIP.

## P1 — Impede producao da peca planejada
1. **`--clean` ausente na main**: a flag `--clean` (MKT-VIDEO-002) existe apenas na branch `feat/ns001-studio-bella-v2`, nao na main. Producao clean exigiu worktree. Corrigido contornando via worktree.
2. **Allowlist do projeto exemplo nao inclui `instagram-feed-image-portrait` (4:5)**: CRIATIVO 01 teve de ser redimensionado via FFmpeg. P2 (contornavel).

## P2 — Prejudica experiencia mas permite produzir
1. **Frontend React/Astryx nao compilado**: fallback HTML legado funciona mas e menos polido.
2. **Fila plan_batch retorna 0 itens**: preflight direto funciona; plan_batch nao lista opcoes.
3. **Review/ZIP exige `pieces` explicito no body**: API nao deriva automaticamente do overview.
4. **Nomes de arquivo da biblioteca nao mapeiam para nomes legiveis**: `v-xxx.png` em vez de `abertura.png`.

## P3 — Melhoria futura
1. Compilar frontend React/Astryx (`npm ci && npm run build` em `tools/studio/frontend`).
2. Adicionar perfis 4:5 na allowlist do projeto exemplo.
3. Integrar `--clean` na main.
4. Mapear nomes legiveis na biblioteca.
