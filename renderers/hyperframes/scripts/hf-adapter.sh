#!/usr/bin/env bash
# Executa o adaptador HyperFrames (adapter/hf_adapter.mjs) com caches confinados
# a <RAIZ>/.workspace/tmp/<tarefa>; HYPERFRAMES_TASK define a tarefa (padrao hf001). Uso:
#   bash renderers/hyperframes/scripts/hf-adapter.sh --profile-json <perfil.json> \
#     --root <raiz> --tenant marca-salao --workdir <dir> --out <mp4> [opcoes]
set -euo pipefail

# HF-005.9 (C1): checkpoints de diagnostico gated por HF005_DIAG (arquivo). Escrita
# sincrona (printf >>) para sobreviver a encerramento abrupto. Sem segredos.
_hf005_diag() {
  [ -n "${HF005_DIAG:-}" ] || return 0
  local target root resolved
  target="$HF005_DIAG"
  if command -v cygpath >/dev/null 2>&1; then
    case "$target" in
      [A-Za-z]:[\\/]*|[\\/][\\/]*) target="$(cygpath -u "$target" 2>/dev/null || printf '%s' "$target")" ;;
    esac
  fi
  case "$target" in
    /*) ;;
    *) echo "ERRO: HF005_DIAG deve ser um caminho absoluto." >&2; return 1 ;;
  esac
  root="$(git rev-parse --show-toplevel 2>/dev/null)" || { echo "ERRO: raiz Git indisponivel para HF005_DIAG." >&2; return 1; }
  root="$(cd "$root" && pwd -P)"
  resolved="$(realpath -m -- "$target" 2>/dev/null)" || { echo "ERRO: HF005_DIAG invalido." >&2; return 1; }
  case "$resolved" in
    "$root"/.workspace/*) ;;
    *) echo "ERRO: HF005_DIAG deve ficar sob <raiz>/.workspace." >&2; return 1 ;;
  esac
  if [ -e "$resolved" ] && [ ! -f "$resolved" ]; then
    echo "ERRO: HF005_DIAG deve ser um arquivo regular." >&2
    return 1
  fi
  printf '%s %s\n' "$(date +%s%3N 2>/dev/null || date +%s)" "$1" >> "$resolved" 2>/dev/null || true
}
_hf005_diag "WRAPPER_STARTED"

# C1 (HF-005.9): BASH_SOURCE pode chegar como caminho Windows (D:\...) quando o
# chamador e o render_hyperframes.py (os.path.realpath converte /d/... -> D:\...).
# O cd do MSYS nao aceita caminho com backslash e a barra invertida; sob set -e o
# script encerraria 1 antes de qualquer checkpoint. Normaliza para POSIX via cygpath.
_hf005_src="${BASH_SOURCE[0]}"
if command -v cygpath >/dev/null 2>&1; then
  case "$_hf005_src" in
    [A-Za-z]:[\\/]*|[\\/][\\/]*) _hf005_src="$(cygpath -u "$_hf005_src" 2>/dev/null || printf '%s' "$_hf005_src")" ;;
  esac
fi
SCRIPT_DIR="$(cd "$(dirname "$_hf005_src")" && pwd)"
_hf005_diag "SCRIPT_DIR_OK"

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
