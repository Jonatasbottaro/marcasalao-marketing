#!/usr/bin/env bash
# Wrapper portavel da CLI HyperFrames com caches em <RAIZ>/.workspace/tmp/<tarefa>.
# HYPERFRAMES_TASK define a tarefa (padrao hf001).
# Uso: bash renderers/hyperframes/scripts/hf.sh <comandos...>   (ex.: doctor --json)
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# pwd -W devolve C:/... no Git Bash; Node no Windows nao resolve /c/....
HF_RUNTIME_DIR="$(cd "$SCRIPT_DIR/.." && pwd -W 2>/dev/null || pwd)"
# shellcheck source=../config/env.sh
source "$SCRIPT_DIR/../config/env.sh"
GUARD_PRELOAD="$HF_RUNTIME_DIR/adapter/page-network-guard.cjs"
if [ ! -f "$GUARD_PRELOAD" ]; then
  echo "ERRO: guard de rede ausente: $GUARD_PRELOAD" >&2
  exit 1
fi
# A CLI direta tambem nasce com o guard; chamadas fora deste wrapper continuam
# sem cobertura e sao um risco residual documentado.
export NODE_OPTIONS="${NODE_OPTIONS:+$NODE_OPTIONS }--require \"$GUARD_PRELOAD\""
export PRODUCER_RESTRICT_PAGE_NETWORK=1
cd "$HF_RUNTIME_DIR"
# Executa o binario local diretamente: npx no Windows nao aceita o NODE_OPTIONS
# com caminho citado e retorna "Could not determine Node.js install directory".
exec node "$HF_RUNTIME_DIR/node_modules/hyperframes/bin/hyperframes.mjs" "$@"
