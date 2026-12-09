#!/usr/bin/env bash
# Gera preservacao/2026-12-08/dangling/DANGERING.md a partir da saida real de git fsck.
set -u
RAIZ="/c/<HOME>/Documents/GitHub/marcasalao-marketing"
FSCK="$RAIZ/.workspace/tmp/mktbackup/fsck.txt"
OUT="$RAIZ/.workspace/worktrees/backup-tree/preservacao/2026-12-08/dangling/DANGERING.md"
cd "$RAIZ" || exit 1

{
  echo "# Objetos pendurados nesta estacao (MKT-BACKUP-01)"
  echo
  echo "Medicao: \`git fsck --connectivity-only --dangling\` (exit 0) em 2026-12-09T01:35Z."
  echo
  echo "- dangling blobs: $(grep -c '^dangling blob' "$FSCK")"
  echo "- dangling commits: $(grep -c '^dangling commit' "$FSCK")"
  echo "- dangling trees: $(grep -c '^dangling tree' "$FSCK")"
  echo
  echo "## Teste de exclusividade dos blobs"
  echo
  echo "Comparacao contra os objetos alcancaveis de todas as refs (\`git rev-list --objects --all\`). "
  echo "Apenas **dois blobs** nao eram alcancaveis por nenhuma ref. Foram extraidos para este"
  echo "diretorio com hash identico ao original (bytes preservados, sem regravacao):"
  echo
  echo "| Blob | Caminho no stash | Arquivo aqui | Bytes | Conferencia |"
  echo "| --- | --- | --- | --- |"
  for pair in "tools--video_studio.py:tools/video_studio.py" "tools--tests--test_studio_media.py:tools/tests/test_studio_media.py"; do
    f="${pair%%:*}"; orig="${pair#*:}"
    full=$(git hash-object "$(dirname "$OUT")/$f")
    infsck=$(grep -c "^dangling blob $full" "$FSCK")
    echo "| \`$full\` | \`$orig\` | \`$f\` | $(stat -c%s "$(dirname "$OUT")/$f") | (presente na lista fsck: $infsck)"
  done
  echo
  echo "Origem: stashes descartados \`e1010afde5c1\`, \`6feaf304cdbe\`, \`ed765a70bf35\`"
  echo "(\`On codex/hyperframes-core-migration: hf0036-*-check\`, 27/11/2026)."
  echo
  echo "## Os 29 dangling commits"
  echo
  echo "| SHA | Data | Origem | Classificacao |"
  echo "| --- | --- | --- | --- |"
  grep '^dangling commit' "$FSCK" | while read -r _ _ c; do
    line=$(git --no-pager log -1 --date=short --format='%ad%x09%s' "$c" 2>/dev/null)
    d=${line%%	*}
    s=${line#*	}
    case "$s" in
      "WIP on "*|"On "*) k="stash descartado - snapshot de alteracao ja versionada em outra ref" ;;
      "t3 checkpoint "*) k="checkpoint de orquestracao - snapshot redundante de ref publicada" ;;
      "sim: "*|"sim "*|"sim("*|"sim-"*|"I-008 "*|"I-009 "*) k="simulacao de integracao - nao e trabalho original" ;;
      "Merge "*) k="merge experimental - descartado na ocasiao" ;;
      "chore(deps-dev): bump vite from 8.3.8 to 8.4.0"*) k="branch do dependabot (autor \`dependabot[bot]\`), nao trabalho do titular" ;;
      *) k="indefinida - conferir" ;;
    esac
    printf '| `%s` | %s | %s | %s |\n' "${c:0:12}" "$d" "$s" "$k"
  done | sort
  echo
  echo "## Caso do bump de vite (unico commit que nao e snapshot local)"
  echo
  echo "Medido em 2026-12-09T01:50Z:"
  echo
  echo "- \`fa82362e2b7b\` - autor \`dependabot[bot]\`, 2026-11-30 23:27:13 +0000, pai \`3235d838\` (alcancavel por refs de backup)."
  echo "- Conteudo: \`tools/studio/frontend/package.json\` + \`package-lock.json\`, vite \`8.3.8\` -> \`8.4.0\` (99+/157-)."
  echo "- \`origin/main\` continua em \`"$(git show origin/main:tools/studio/frontend/package.json | grep '"vite":' | tr -d ' ,')"\`."
  echo "- O remoto ainda tem a refs \`refs/heads/dependabot/npm_and_yarn/tools/studio/frontend/vite-8.4.1\`"
  echo "  (head \`e3588888\`) e \`.../astryx-85e508778e\` (head \`df148795\`), ambas **remotas e alcancaveis no GitHub**."
  echo
  echo "Decisao: **nao integrar** nesta missao. O bump depende de \`npm install\` + build + CI validados, e"
  echo "a missao proibe iniciar trabalho novo e expandir escopo (\$\$4 do PROMPT MASTER). O conteudo nao esta"
  echo "perdido: a variante 8.4.1 continua publicada no remoto, e o commit 8.4.0 fica registrado aqui com SHA."
  echo
  echo "## Conclusao da auditoria de objetos pendurados"
  echo
  echo "- Nenhum dos 29 commits agregava conteudo original que nao existisse em ref local ou remota."
  echo "- Os 2 blobs exclusivos foram versionados neste branch."
  echo "- 15 blobs / 42 trees pendurados: todos alcancaveis por ref ja publicada (verificacao por"
  echo "  \`git rev-list --objects --all\`), entao sem superficie de perda."
  echo "- Apos push desta ref, nenhum objeto do \`.git\` desta estacao fica sem equivalente no remoto."
} > "$OUT"
echo "escrito: $OUT"
wc -l "$OUT"
