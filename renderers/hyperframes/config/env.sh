# Confinamento de caches e temporarios dentro de <RAIZ>/.workspace/tmp/<tarefa>.
# HYPERFRAMES_TASK seleciona um nome simples de tarefa; o padrao hf001 preserva
# os fluxos anteriores. <RAIZ> e o checkout ATIVO resolvido por git rev-parse.
# --show-toplevel. Nao fixa caminho de maquina.
#
# Nao sobrescreve HOME/USERPROFILE. O Chrome 158 trava quando o perfil do
# Windows e redirecionado para .workspace; os caches do HyperFrames/Puppeteer
# ficam confinados por HYPERFRAMES_CACHE_DIR, TEMP/TMP e XDG_CACHE_HOME.

HF001_ROOT="$(git rev-parse --show-toplevel 2>/dev/null)"
if [ -z "$HF001_ROOT" ]; then
  echo "ERRO: nao foi possivel resolver a raiz do checkout ativo (git rev-parse --show-toplevel)" >&2
  return 1 2>/dev/null || exit 1
fi
HF001_ROOT="$(cd "$HF001_ROOT" && pwd -P)"
if [ ! -f "$HF001_ROOT/AGENTS.md" ]; then
  echo "ERRO: raiz resolvida invalida (sem AGENTS.md): '$HF001_ROOT'" >&2
  return 1 2>/dev/null || exit 1
fi

HF_TASK_NAME="${HYPERFRAMES_TASK:-hf001}"
if [[ ! "$HF_TASK_NAME" =~ ^[A-Za-z0-9][A-Za-z0-9._-]*$ ]] || [[ "$HF_TASK_NAME" == *..* ]]; then
  echo "ERRO: HYPERFRAMES_TASK deve ser um nome simples de tarefa, sem caminho ou '..'." >&2
  return 1 2>/dev/null || exit 1
fi

mkdir -p "$HF001_ROOT/.workspace/tmp"
HF_TMP_BASE="$(cd "$HF001_ROOT/.workspace/tmp" && pwd -P)"
case "$HF_TMP_BASE" in
  "$HF001_ROOT"/*) ;;
  *) echo "ERRO: .workspace/tmp resolve fora da raiz do checkout: '$HF_TMP_BASE'" >&2; return 1 2>/dev/null || exit 1 ;;
esac
HF001_TMP="$HF_TMP_BASE/$HF_TASK_NAME"
if [ -L "$HF001_TMP" ]; then
  echo "ERRO: diretorio de tarefa e symlink: '$HF001_TMP'" >&2
  return 1 2>/dev/null || exit 1
fi
mkdir -p "$HF001_TMP"
HF001_TMP="$(cd "$HF001_TMP" && pwd -P)"
case "$HF001_TMP" in
  "$HF_TMP_BASE"/*) ;;
  *) echo "ERRO: diretorio de tarefa resolve fora de .workspace/tmp: '$HF001_TMP'" >&2; return 1 2>/dev/null || exit 1 ;;
esac

# Runtime HyperFrames instalado no checkout ativo (renderers/hyperframes/node_modules).
# Em worktrees sem o runtime, emite erro claro em vez de fallthrough silencioso.
if [ ! -d "$HF001_ROOT/renderers/hyperframes/node_modules/hyperframes" ]; then
  echo "ERRO: runtime HyperFrames nao instalado em '$HF001_ROOT/renderers/hyperframes/node_modules/'." >&2
  echo "      Execute 'npm ci' em renderers/hyperframes/ ou use o checkout que contem o runtime." >&2
  return 1 2>/dev/null || exit 1
fi

# FFmpeg portavel: procura no checkout ativo e, em fallback, no checkout principal
# (para worktrees que compartilham o .workspace/tools/ffmpeg do principal).
HF001_FFMPEG_DIR="$HF001_ROOT/.workspace/tools/ffmpeg"
if [ ! -d "$HF001_FFMPEG_DIR" ]; then
  HF001_GIT_COMMON="$(git rev-parse --git-common-dir 2>/dev/null)"
  if [ -n "$HF001_GIT_COMMON" ]; then
    case "$HF001_GIT_COMMON" in
      /*)              _MAIN_ROOT="$(cd "$HF001_GIT_COMMON/.." && pwd)" ;;
      [A-Za-z]:[/\\]*) _MAIN_ROOT="$(cd "$HF001_GIT_COMMON/.." && pwd)" ;;
      *)               _MAIN_ROOT="$(cd "$(pwd)/$HF001_GIT_COMMON/.." && pwd)" ;;
    esac
    if [ -d "$_MAIN_ROOT/.workspace/tools/ffmpeg" ]; then
      HF001_FFMPEG_DIR="$_MAIN_ROOT/.workspace/tools/ffmpeg"
    fi
  fi
fi

mkdir -p "$HF001_TMP/npm-cache" "$HF001_TMP/temp" "$HF001_TMP/puppeteer" "$HF001_TMP/xdg-cache" "$HF001_TMP/hyperframes-cache"

export npm_config_cache="$HF001_TMP/npm-cache"
export TEMP="$HF001_TMP/temp"
export TMP="$HF001_TMP/temp"
export TMPDIR="$HF001_TMP/temp"
export PUPPETEER_CACHE_DIR="$HF001_TMP/puppeteer"
export XDG_CACHE_HOME="$HF001_TMP/xdg-cache"
export HYPERFRAMES_FONT_CACHE_DIR="$HF001_TMP/font-cache"
export HYPERFRAMES_CACHE_DIR="$HF001_TMP/hyperframes-cache"
export PRODUCER_RESTRICT_PAGE_NETWORK=1
# HOME/USERPROFILE nao sao redirecionados: o Chrome 158 trava na inicializacao
# quando o perfil do Windows aponta para .workspace. O cache do HyperFrames fica
# confinado por HYPERFRAMES_CACHE_DIR e o perfil do Puppeteer por TEMP/TMP.

# O chrome-headless-shell 158.0.8127.88 baixado pelo HyperFrames aborta no
# Windows com STATUS_BREAKPOINT (2147483651 / 0x80000003) quando o sandbox do
# Chrome esta ativo. O Chrome completo instalado inicia com sandbox e e a
# escolha segura; nao desativamos o sandbox silenciosamente. Um caminho
# explicito em HYPERFRAMES_BROWSER_PATH sempre tem precedencia.
if [ -z "${HYPERFRAMES_BROWSER_PATH:-}" ]; then
  case "$(uname -s 2>/dev/null)" in
    MINGW*|MSYS*|CYGWIN*)
      HF001_CHROME_CANDIDATES=(
        "/c/Program Files/Google/Chrome/Application/chrome.exe"
        "/c/Program Files (x86)/Google/Chrome/Application/chrome.exe"
      )
      if [ -n "${LOCALAPPDATA:-}" ] && command -v cygpath >/dev/null 2>&1; then
        HF001_CHROME_CANDIDATES+=("$(cygpath -u "$LOCALAPPDATA")/Google/Chrome/Application/chrome.exe")
      fi
      if command -v cygpath >/dev/null 2>&1; then
        for HF001_CHROME in "${HF001_CHROME_CANDIDATES[@]}"; do
          if [ -f "$HF001_CHROME" ]; then
            export HYPERFRAMES_BROWSER_PATH="$(cygpath -m "$HF001_CHROME")"
            break
          fi
        done
      fi
      unset HF001_CHROME HF001_CHROME_CANDIDATES
      if [ -z "${HYPERFRAMES_BROWSER_PATH:-}" ]; then
        echo "AVISO: Chrome completo nao encontrado; o chrome-headless-shell 158 pode abortar no Windows. Defina HYPERFRAMES_BROWSER_PATH." >&2
      fi
      ;;
  esac
fi

# FFmpeg portavel: adiciona ao PATH quando presente (resolucao acima).
# Em CI (Ubuntu) o FFmpeg do sistema entra pelo PATH normal.
export HF001_FFMPEG_DIR
if [ -d "$HF001_FFMPEG_DIR" ]; then
  export PATH="$HF001_FFMPEG_DIR:$PATH"
fi

# Skills HyperFrames ficam versionadas no repositorio (.agents/skills/);
# init nao deve consulta-las no GitHub nem instalar por conta propria.
export HYPERFRAMES_SKIP_SKILLS=1
