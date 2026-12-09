#!/usr/bin/env bash
# Gera as linhas da tabela de dangling commits (MKT-BACKUP-01). Somente leitura.
set -u
FSCK="/c/<HOME>/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mktbackup/fsck.txt"
cd "/c/<HOME>/Documents/GitHub/marcasalao-marketing" || exit 1

grep '^dangling commit' "$FSCK" | while read -r _ _ c; do
  line=$(git --no-pager log -1 --date=short --format='%ad%x09%s' "$c" 2>/dev/null)
  d=${line%%	*}
  s=${line#*	}
  case "$s" in
    "WIP on "*|"On "*) k="stash descartado" ;;
    *"checkpoint"*) k="checkpoint de orquestracao" ;;
    "sim I-006: "*|"simulacao "*|"I-008 "*|"I-009 "*) k="simulacao de integracao" ;;
    "Merge "*) k="merge experimental" ;;
    *) k="outro" ;;
  esac
  printf '%s\t%s\t%s\t%s\n' "${c:0:12}" "$d" "$k" "$s"
done | sort
