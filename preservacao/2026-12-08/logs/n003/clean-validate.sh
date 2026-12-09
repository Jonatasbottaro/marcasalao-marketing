#!/bin/sh
# Validacao em arvore limpa (N-003 fechamento definitivo) no SHA publicado.
# Temporario redirecionado para dentro de <RAIZ>/.workspace/ durante o processo.
set -u
ROOT="C:/Users/Usuario/Documents/GitHub/marcasalao-marketing"
WT="$ROOT/.workspace/worktrees/n003-clean"
LOG="$ROOT/.workspace/logs/n003"
export TMPDIR="$ROOT/.workspace/tmp/n003-clean"
mkdir -p "$TMPDIR"
cd "$WT" || exit 1
echo "SHA=$(git rev-parse HEAD)" > "$LOG/clean-run-meta.txt"
echo "start=$(date -u +%FT%TZ)" >> "$LOG/clean-run-meta.txt"
uname -a >> "$LOG/clean-run-meta.txt" 2>&1
python -V >> "$LOG/clean-run-meta.txt" 2>&1

run() {
  name="$1"; shift
  echo "=== $name start $(date -u +%T)"
  "$@" > "$LOG/clean-$name.out" 2> "$LOG/clean-$name.err"
  echo "=== $name exit=$? end $(date -u +%T)"
}

run smoke python tools/run_tests.py --smoke --json
run fast python tools/run_tests.py --fast --json
run ciworkflows python -m unittest discover -s tools/tests -p "test_ci_workflows.py" -v
run e2e python -m unittest discover -s tests/e2e -v
run audit python tools/release_audit.py --strict --json
run bundler python tools/publish_bundler.py verify --all --json
run doctor python tools/workspace_doctor.py --check --json
run tenants python tools/tenant_validator.py --all --json
echo "ALLDONE $(date -u +%FT%TZ)"
