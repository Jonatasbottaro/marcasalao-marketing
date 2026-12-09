"""Banda render da arvore reconciliada 0899ac7, medida suíte por suíte.

Reusa run_tests._run_group com UM modulo por chamada: e exatamente o caminho de
codigo que `run_tests.py --render` usa para a banda inteira (subprocess filho com
WORKER_FLAG + payload JSON), entao os numeros por suíte sao os mesmos que a banda
produz. O runner agrega todos os modulos num unico processo e so preserva as
ultimas 12 linhas do stderr do filho, entao nao existe granularidade por suíte no
JSON oficial; este driver fornece.
"""

import json
import os
import sys
import time

ROOT = "C:/Users/Usuario/Documents/GitHub/marcasalao-marketing"
W = ROOT + "/.workspace/worktrees/i006-rec41"
L = ROOT + "/.workspace/logs/i006"

sys.path.insert(0, W + "/tools")
import archives_guard  # noqa: E402
import run_tests  # noqa: E402

names = list(run_tests.partition_modules(W)["render"])
print("modulos_render=%d" % len(names), flush=True)

rows = []
started = time.perf_counter()
with archives_guard.ArchivesGuard(W, name="render-suites") as guard:
    for mod in names:
        r = run_tests._run_group(mod, [mod], W)
        rows.append({
            "module": mod,
            "total": r.get("total", 0),
            "failed": r.get("failed", 0),
            "errors": r.get("errors", 0),
            "skipped": r.get("skipped", 0),
            "durationSeconds": r.get("durationSeconds", 0),
            "ok": bool(r.get("ok")),
            "returncode": r.get("returncode"),
            "failureNames": r.get("failureNames", []),
            "tail": r.get("tail", []),
        })
        print("%-32s total=%-3s fail=%s err=%s skip=%-2s %7.1fs %s" % (
            mod, r.get("total", 0), r.get("failed", 0), r.get("errors", 0),
            r.get("skipped", 0), r.get("durationSeconds", 0),
            "OK" if r.get("ok") else "FALHOU"), flush=True)
    guard_report = guard.report

total = sum(r["total"] for r in rows)
failed = sum(r["failed"] for r in rows)
errors = sum(r["errors"] for r in rows)
skipped = sum(r["skipped"] for r in rows)
report = {
    "schemaVersion": run_tests.SCHEMA_VERSION,
    "generatedBy": "rec41_render_suites.py (mesma rotina de _run_group, 1 modulo por chamada)",
    "tree": "0899ac7007c05b8731a4b3d0ed6b519da2300121",
    "worktree": W,
    "mode": "render",
    "partitionCount": len(names),
    "total": total,
    "passed": total - failed - errors - skipped,
    "failed": failed,
    "errors": errors,
    "skipped": skipped,
    "durationSeconds": round(time.perf_counter() - started, 3),
    "ok": all(r["ok"] for r in rows) and bool(guard_report.get("ok")),
    "archivesGuard": guard_report,
    "env": {
        "python": sys.version.split()[0],
        "REQUIRE_RENDER": os.environ.get("REQUIRE_RENDER"),
        "ffmpeg": os.environ.get("FFMPEG_BIN", "via PATH"),
        "path_head": os.environ.get("PATH", "").split(os.pathsep)[0],
    },
    "suites": rows,
}
with open(L + "/rec41-render-suites.json", "w", encoding="utf-8") as fh:
    json.dump(report, fh, ensure_ascii=False, indent=2)
print("AGREGADO total=%s passed=%s failed=%s errors=%s skipped=%s ok=%s guard_ok=%s dur=%.0fs" % (
    total, report["passed"], failed, errors, skipped, report["ok"],
    guard_report.get("ok"), report["durationSeconds"]), flush=True)
print("suites_com_skip:", [r["module"] for r in rows if r["skipped"]], flush=True)
print("suites_com_falha:", [r["module"] for r in rows if not r["ok"]], flush=True)
