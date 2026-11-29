#!/usr/bin/env bash
# Executa o adaptador HyperFrames (adapter/hf_adapter.mjs) com caches confinados
# a <RAIZ>/.workspace/tmp/<tarefa>; HYPERFRAMES_TASK define a tarefa (padrao hf001). Uso:
#   bash renderers/hyperframes/scripts/hf-adapter.sh --profile-json <perfil.json> \
#     --root <raiz> --tenant marca-salao --workdir <dir> --out <mp4> [opcoes]
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# HF-005.9 (C1): checkpoints de diagnostico gated por HF005_DIAG (arquivo). Escrita
# sincrona (echo >>) para sobreviver a encerramento abrupto. Sem segredos.
_hf005_diag() { if [ -n "${HF005_DIAG:-}" ]; then printf '%s %s\n' "$(date +%s%3N 2>/dev/null || date +%s)" "$1" >> "$HF005_DIAG" 2>/dev/null || true; fi; }
_hf005_diag "WRAPPER_STARTED"
# shellcheck source=../config/env.sh
_hf005_diag "ENV_STARTED"
source "$SCRIPT_DIR/../config/env.sh"
_hf005_diag "ENV_COMPLETED"

# No Windows, o Node e um processo nativo e nao resolve o PATH estilo MSYS
# (/c/...). Localiza o FFmpeg que o bash enxerga e o entrega ao Node tambem na
# forma Windows, sem reescrever o PATH inteiro. No Ubuntu o cygpath nao existe
# e o PATH do runner ja e nativo.
HF_FFMPEG_NODE_DIR="${HF001_FFMPEG_DIR:-}"
if [ -z "$HF_FFMPEG_NODE_DIR" ] || [ ! -d "$HF_FFMPEG_NODE_DIR" ]; then
  HF_FFMPEG_BIN="$(command -v ffmpeg || true)"
  if [ -n "$HF_FFMPEG_BIN" ]; then
    HF_FFMPEG_NODE_DIR="$(dirname "$HF_FFMPEG_BIN")"
  fi
fi
HF_NODE_BIN="$(command -v node || true)"
_hf005_diag "NODE_RESOLVED:${HF_NODE_BIN:-none}"
if [ -n "$HF_FFMPEG_NODE_DIR" ] && [ -d "$HF_FFMPEG_NODE_DIR" ] && command -v cygpath >/dev/null 2>&1; then
  if HF_FFMPEG_WIN="$(cygpath -w "$HF_FFMPEG_NODE_DIR" 2>/dev/null)"; then
    export PATH="$HF_FFMPEG_WIN;$PATH"
    # O CLI recusa binarios dentro do projeto no PATH por politica de confianca;
    # o caminho explicito e o contrato suportado para o FFmpeg portavel local.
    if [ -f "$HF_FFMPEG_NODE_DIR/ffmpeg.exe" ]; then
      export HYPERFRAMES_FFMPEG_PATH="$(cygpath -w "$HF_FFMPEG_NODE_DIR/ffmpeg.exe")"
    fi
    if [ -f "$HF_FFMPEG_NODE_DIR/ffprobe.exe" ]; then
      export HYPERFRAMES_FFPROBE_PATH="$(cygpath -w "$HF_FFMPEG_NODE_DIR/ffprobe.exe")"
    fi
  fi
fi
exec "${HF_NODE_BIN:-node}" "$SCRIPT_DIR/../adapter/hf_adapter.mjs" "$@"
