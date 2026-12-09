"""Retoma a medicao por suite da banda --render apos interrupcao externa.

O run das 23:48:38Z foi morto pelo harness em 13/25 modulos. Este driver:

  1. reconstroi as 13 linhas ja medidas a partir de rec41-render2.log;
  2. executa somente os modulos faltantes pelo MESMO caminho do runner
     (run_tests._run_group), sob ArchivesGuard proprio;
  3. confere cada suite contra a expectativa estatica do TestLoader
     (rec41-loader-counts.json);
  4. grava a tabela completa consolidada em rec41-render-suites.json com a
     origem de cada linha (run-1 / run-2), para o relatorio poder dizer que a
     granularidade por suite vem de dois runs e o agregado, de um run unico.

100% stdlib; nada escreve fora de <RAIZ>/.workspace/.
"""

from __future__ import annotations

import json
import os
import re
import sys
import time

R = "C:/Users/Usuario/Documents/GitHub/marcasalao-marketing"
W = R + "/.workspace/worktrees/i006-rec41"
L = R + "/.workspace/logs/i006"

sys.path.insert(0, W + "/tools")
import archives_guard  # noqa: E402
import run_tests  # noqa: E402

ROW = re.compile(
    r"^(test_\w+)\s+total=(\d+)\s+fail=(\d+)\s+err=(\d+)\s+skip=(\d+)\s+([\d.]+)s\s+(\S+)"
)


def parse_previous(log_path: str) -> dict:
    rows = {}
    if not os.path.exists(log_path):
        return rows
    with open(log_path, encoding="utf-8", errors="replace") as handle:
        for line in handle:
            match = ROW.match(line.strip())
            if not match:
                continue
            name, total, fail, err, skip, dur, verdict = match.groups()
            rows[name] = {
                "module": name,
                "total": int(total),
                "failed": int(fail),
                "errors": int(err),
                "skipped": int(skip),
                "durationSeconds": float(dur),
                "ok": verdict == "OK",
                "failureNames": [],
                "source": "run-1 (23:48:38Z, interrompido)",
            }
    return rows


def loader_counts() -> dict:
    path = L + "/rec41-loader-counts.json"
    if not os.path.exists(path):
        return {}
    data = json.load(open(path, encoding="utf-8"))
    render = data.get("render", {})
    return render.get("por_modulo", render)


def main() -> int:
    order = list(run_tests.partition_modules(W)["render"])
    done = parse_previous(L + "/rec41-render2.log")
    expected = loader_counts()
    missing = [m for m in order if m not in done]

    print("### etapa1-resumo", flush=True)
    print("reaproveitadas=%s faltantes=%s" % (len(done), len(missing)), flush=True)
    for name in missing:
        print("  pendente: %s (esperado %s)" % (name, expected.get(name, "?")), flush=True)

    started = time.perf_counter()
    fresh: dict = {}
    with archives_guard.ArchivesGuard(W, name="render-suites-resume") as guard:
        for mod in missing:
            res = run_tests._run_group(mod, [mod], W)
            fresh[mod] = {
                "module": mod,
                "total": res.get("total", 0),
                "failed": res.get("failed", 0),
                "errors": res.get("errors", 0),
                "skipped": res.get("skipped", 0),
                "durationSeconds": res.get("durationSeconds", 0.0),
                "ok": bool(res.get("ok")),
                "failureNames": res.get("failureNames", []),
                "tail": res.get("tail", []),
                "source": "run-2 (retomada)",
            }
            row = fresh[mod]
            print(
                "%-32s total=%-4s fail=%s err=%s skip=%-4s %8.1fs %s  esperado=%s"
                % (
                    mod,
                    row["total"],
                    row["failed"],
                    row["errors"],
                    row["skipped"],
                    row["durationSeconds"],
                    "OK" if row["ok"] else "FALHOU",
                    expected.get(mod, "?"),
                ),
                flush=True,
            )
            for name in row["failureNames"]:
                print("    FALHA:", name, flush=True)

    rows = [done[m] for m in order if m in done] + [fresh[m] for m in order if m in fresh]
    totals = {
        key: sum(r[key] for r in rows) for key in ("total", "failed", "errors", "skipped")
    }
    report = {
        "generatedBy": "tools/logs/i006/rec41_render_suites_resume.py",
        "root": W,
        "head": "0899ac7007c05b8731a4b3d0ed6b519da2300121",
        "order": order,
        "loaderExpected": expected,
        "suites": rows,
        "total": totals["total"],
        "failed": totals["failed"],
        "errors": totals["errors"],
        "skipped": totals["skipped"],
        "passed": totals["total"] - totals["failed"] - totals["errors"] - totals["skipped"],
        "ok": all(r["ok"] for r in rows),
        "durationSeconds": round(time.perf_counter() - started, 1),
        "archivesGuard": guard.report,
        "note": (
            "Granularidade obtida em dois runs: 13 suites do run interrompido das "
            "23:48:38Z e %d da retomada. O agregado canônico e o do run unico de "
            "tools/run_tests.py --render --json." % len(fresh)
        ),
    }
    json.dump(report, open(L + "/rec41-render-suites.json", "w", encoding="utf-8"),
              ensure_ascii=False, indent=2)

    print(
        "AGREGADO-POR-SUITE total=%s passed=%s failed=%s errors=%s skipped=%s ok=%s "
        "guard_ok=%s dur=%.0fs"
        % (
            report["total"], report["passed"], report["failed"], report["errors"],
            report["skipped"], report["ok"], guard.report["ok"], report["durationSeconds"],
        ),
        flush=True,
    )
    expect_total = sum(int(v) for v in expected.values()) if expected else 0
    print("conferencia_testloader esperado=%s obtido=%s igual=%s"
          % (expect_total, report["total"], expect_total == report["total"]), flush=True)
    print("suites_com_skip:", [r["module"] for r in rows if r["skipped"]], flush=True)
    print("suites_com_falha:", [r["module"] for r in rows if not r["ok"]], flush=True)
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
