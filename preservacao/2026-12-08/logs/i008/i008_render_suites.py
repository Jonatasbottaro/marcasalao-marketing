"""I-008 §6 — re-execução das 14 suítes de render na árvore combinada C3.

Subconjunto derivado do fecho transitivo de dependências (i008-plan-testes.json):
a pilha altera apenas tools/produce_video.py e tools/render_hyperframes.py em código
de produção sobre T0, e as suítes alcançadas por eles são reexecutadas. As outras 11
são transferíveis de T0 por identidade de blob.

Mesmo caminho do runner oficial (run_tests._run_group) sob ArchivesGuard próprio +
blindagem manual dos masters de mídia, porque em worktree o ArchivesGuard é vacuo
(filesBefore=0) — ver I-006 Q.3.1.

100% stdlib; nada escreve fora de <RAIZ>/.workspace/.
"""

from __future__ import annotations

import json
import os
import sys
import time
import unittest

R = "C:/Users/Usuario/Documents/GitHub/marcasalao-marketing"
W = R + "/.workspace/worktrees/i008-stack"
L = R + "/.workspace/logs/i008"
MEDIA = R + "/.workspace/archives"

sys.path.insert(0, W + "/tools")
import archives_guard  # noqa: E402
import run_tests  # noqa: E402

RERUN = [
    "test_campaign_proof", "test_campaign_studio_e2e", "test_produce_video",
    "test_queue_process_restart", "test_recording_cuts", "test_scene_framing_preview",
    "test_studio_media", "test_studio_preflight", "test_studio_queue",
    "test_studio_queue_finalization", "test_studio_templates", "test_studio_video_api",
    "test_studio_work_backup", "test_video_studio",
]


def snapshot_media() -> dict:
    out = {}
    if not os.path.isdir(MEDIA):
        return out
    for base, _dirs, files in os.walk(MEDIA):
        for name in files:
            if name.endswith((".mp4", ".png", ".jpg", ".zip")):
                p = os.path.join(base, name)
                try:
                    out[p] = archives_guard.sha256_file(p)
                except OSError:
                    out[p] = "ERRO"
    return out


def loader_expectation(mods):
    sys_path_backup = list(sys.path)
    sys.path.insert(0, W + "/tools/tests")
    expected = {}
    for m in mods:
        try:
            mod = __import__(m)
            expected[m] = unittest.TestLoader().loadTestsFromModule(mod).countTestCases()
        except Exception as exc:  # registro, não silenciamento
            expected[m] = f"ERRO: {exc}"
    sys.path[:] = sys_path_backup
    return expected


def main() -> int:
    head = run_tests  # apenas para deixar claro que o runner é o da árvore C3
    del head
    order = [m for m in run_tests.partition_modules(W)["render"] if m in RERUN]
    skipped_by_plan = sorted(set(RERUN) - set(order))
    print("### preflight", flush=True)
    print("  worktree:", W)
    print("  head atual:", os.popen(f'git -C "{W}" rev-parse HEAD').read().strip())
    print("  render total da partição:", len(run_tests.partition_modules(W)["render"]))
    print("  suítes no plano:", len(RERUN), " na partição render:", len(order))
    if skipped_by_plan:
        print("  ATENÇÃO — fora da partição render:", skipped_by_plan, flush=True)

    expected = loader_expectation(order)
    print("  expectativa_testloader:", expected, flush=True)

    before = snapshot_media()
    print("  masters_antes:", len(before), flush=True)

    started = time.perf_counter()
    rows = []
    with archives_guard.ArchivesGuard(W, name="i008-render-suites") as guard:
        for mod in order:
            res = run_tests._run_group(mod, [mod], W)
            row = {
                "module": mod,
                "total": res.get("total", 0),
                "failed": res.get("failed", 0),
                "errors": res.get("errors", 0),
                "skipped": res.get("skipped", 0),
                "durationSeconds": res.get("durationSeconds", 0.0),
                "ok": bool(res.get("ok")),
                "failureNames": res.get("failureNames", []),
                "tail": res.get("tail", []),
                "loaderExpected": expected.get(mod),
            }
            rows.append(row)
            print(
                "%-32s total=%-4s fail=%s err=%s skip=%-4s %8.1fs %s  esperado=%s"
                % (mod, row["total"], row["failed"], row["errors"], row["skipped"],
                   row["durationSeconds"], "OK" if row["ok"] else "FALHOU",
                   row["loaderExpected"]),
                flush=True,
            )
            for name in row["failureNames"]:
                print("    FALHA:", name, flush=True)

    after = snapshot_media()
    diff = sorted(
        k for k in set(before) | set(after) if before.get(k) != after.get(k)
    )
    totals = {k: sum(r[k] for r in rows) for k in ("total", "failed", "errors", "skipped")}
    report = {
        "generatedBy": ".workspace/logs/i008/i008_render_suites.py",
        "root": W,
        "head": os.popen(f'git -C "{W}" rev-parse HEAD').read().strip(),
        "tree": os.popen(f'git -C "{W}" rev-parse "HEAD^{{tree}}"').read().strip(),
        "order": order,
        "plan": RERUN,
        "fora_da_particao": skipped_by_plan,
        "suites": rows,
        "total": totals["total"],
        "failed": totals["failed"],
        "errors": totals["errors"],
        "skipped": totals["skipped"],
        "passed": totals["total"] - totals["failed"] - totals["errors"] - totals["skipped"],
        "ok": all(r["ok"] for r in rows),
        "durationSeconds": round(time.perf_counter() - started, 1),
        "archivesGuard": guard.report,
        "masters": {"antes": len(before), "depois": len(after), "diferados": diff},
    }
    json.dump(report, open(L + "/i008-render-suites.json", "w", encoding="utf-8"),
              ensure_ascii=False, indent=2)
    print(
        "AGREGADO-I008 total=%s passed=%s failed=%s errors=%s skipped=%s ok=%s "
        "guard_ok=%s masters_diff=%s dur=%.0fs"
        % (report["total"], report["passed"], report["failed"], report["errors"],
           report["skipped"], report["ok"], guard.report["ok"], len(diff),
           report["durationSeconds"]),
        flush=True,
    )
    print("conferencia_testloader:",
          {r["module"]: (r["total"], r["loaderExpected"])
           for r in rows if r["total"] != r["loaderExpected"]},
          flush=True)
    print("suites_com_falha:", [r["module"] for r in rows if not r["ok"]], flush=True)
    print("suites_com_skip:", [r["module"] for r in rows if r["skipped"]], flush=True)
    return 0 if report["ok"] and not diff else 1


if __name__ == "__main__":
    raise SystemExit(main())
