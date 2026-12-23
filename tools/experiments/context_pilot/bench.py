"""Runner de benchmark documental do piloto (AUD-02.4B).

Modalidades:
  A - git grep (linha de base textual, repositório rastreado exceto .agents)
  B - SQLite FTS5 (índice documental local)

Uso:
  python -m tools.experiments.context_pilot.bench --root . --db <indice.db> \
      --ground-truth <ground-truth.json> --out <resultado.json> [--reps 5]
"""

from __future__ import annotations

import argparse
import json
import pathlib
import statistics
import subprocess
import time

from .indexer import ContextIndex

TOP_K = 10


def _git_grep(root: pathlib.Path, pattern: str, scope: list[str] | None = None, name_terms: list[str] | None = None) -> tuple[list[str], int, int, float]:
    t0 = time.perf_counter()
    pathspec = scope or ["."]
    proc = subprocess.run(
        ["git", "grep", "-n", "-i", "-E", pattern, "--", *pathspec, ":(exclude).agents"],
        cwd=root,
        capture_output=True,
        text=True,
        errors="replace",
    )
    elapsed = time.perf_counter() - t0
    lines = [l for l in proc.stdout.splitlines() if l]
    scores: dict[str, int] = {}
    chars = 0
    for line in lines:
        path = line.split(":", 1)[0]
        scores[path] = scores.get(path, 0) + 1
        chars += len(line)
    # pesquisa por nomes de arquivos (git ls-files), parte competente da linha de base
    if name_terms:
        listing = subprocess.run(["git", "ls-files", "--", *pathspec], cwd=root, capture_output=True, text=True, errors="replace").stdout.splitlines()
        for path in listing:
            low = path.lower()
            if any(t in low for t in name_terms):
                scores[path] = scores.get(path, 0) + 3
    ranked = [p for p, _ in sorted(scores.items(), key=lambda kv: (-kv[1], kv[0]))][:TOP_K]
    return ranked, len(lines), chars, elapsed


def _fts(idx: ContextIndex, query: str) -> tuple[list[str], int, int, int, float]:
    t0 = time.perf_counter()
    rows = idx.query(query, limit=TOP_K, mode="any")
    elapsed = time.perf_counter() - t0
    files = []
    for r in rows:
        if r["path"] not in files:
            files.append(r["path"])
    snippet_chars = sum(len(r["snippet"] or "") for r in rows)
    body_chars = sum(r["body_bytes"] for r in rows)
    return files, snippet_chars, body_chars, len(rows), elapsed


def _metrics(found: list[str], mandatory: list[str], relevant_all: list[str], incorrect: list[str]) -> dict:
    found_set = set(found)
    rel = found_set & set(relevant_all)
    precision = len(rel) / len(found_set) if found_set else None
    recall = len(found_set & set(mandatory)) / len(mandatory) if mandatory else None
    f1 = None
    if precision is not None and recall is not None and (precision + recall) > 0:
        f1 = 2 * precision * recall / (precision + recall)
    return {
        "retrieved": len(found_set),
        "relevant_retrieved": len(rel),
        "mandatory_found": sorted(found_set & set(mandatory)),
        "mandatory_missing": sorted(set(mandatory) - found_set),
        "precision": precision,
        "recall": recall,
        "f1": f1,
        "incorrect_hits": sorted(found_set & set(incorrect)),
    }


def _agg(values):
    vals = [v for v in values if v is not None]
    if not vals:
        return None
    return {"median": statistics.median(vals), "min": min(vals), "max": max(vals)}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--db", required=True)
    ap.add_argument("--ground-truth", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--reps", type=int, default=5)
    args = ap.parse_args(argv)

    root = pathlib.Path(args.root).resolve()
    gt = json.loads(pathlib.Path(args.ground_truth).read_text(encoding="utf-8"))
    results = {"source_sha": gt["source_sha"], "corpus_id": gt["corpus_id"], "reps": args.reps, "top_k": TOP_K, "queries": {}}

    with ContextIndex(pathlib.Path(args.db)) as idx:
        # aquecimento
        _git_grep(root, gt["queries"][0]["a_pattern"], gt["queries"][0].get("a_scope"), gt["queries"][0].get("name_terms"))
        idx.query(gt["queries"][0]["b_query"], limit=TOP_K, mode="any")

        for q in gt["queries"]:
            rec = {"id": q["id"], "question": q["question"], "modalities": {}}
            mand_docs = q.get("mandatory_docs", [])
            mand_code = q.get("mandatory_code", [])
            acceptable = q.get("acceptable", [])
            incorrect = q.get("incorrect", [])

            if q["modalities"].get("A"):
                runs = [_git_grep(root, q["a_pattern"], q.get("a_scope"), q.get("name_terms")) for _ in range(args.reps)]
                ranked = runs[0][0]
                times = [r[3] for r in runs]
                rec["modalities"]["A"] = {
                    "files": ranked,
                    "matches": runs[0][1],
                    "output_chars": runs[0][2],
                    "time_s": {"median": statistics.median(times), "min": min(times), "max": max(times)},
                    **_metrics(ranked, mand_docs + mand_code, mand_docs + mand_code + acceptable, incorrect),
                    "note": "ranking = nº de linhas casadas por arquivo, top 10; cobre código e documentação",
                }

            if q["modalities"].get("B"):
                runs = [_fts(idx, q["b_query"]) for _ in range(args.reps)]
                files, snip_chars, body_chars, nrows, _ = runs[0]
                times = [r[4] for r in runs]
                rec["modalities"]["B"] = {
                    "files": files,
                    "rows": nrows,
                    "snippet_chars": snip_chars,
                    "body_chars_of_hits": body_chars,
                    "time_s": {"median": statistics.median(times), "min": min(times), "max": max(times)},
                    **_metrics(files, mand_docs, mand_docs + acceptable, incorrect),
                    "note": "índice somente de Markdown; recall calculado sobre mandatory_docs (código é NAO_APLICAVEL)",
                }

            if not q["modalities"].get("A") and not q["modalities"].get("B"):
                rec["modalities"]["A"] = "NAO_APLICAVEL"
                rec["modalities"]["B"] = "NAO_APLICAVEL"
            if not q["modalities"].get("C"):
                rec["modalities"]["C"] = "NAO_APLICAVEL"
            if not q["modalities"].get("D"):
                rec["modalities"]["D"] = "NAO_APLICAVEL"
            results["queries"][q["id"]] = rec

    summary = {"A": {}, "B": {}}
    for m in ("A", "B"):
        f1s, prec, rec_, times = [], [], [], []
        for rec in results["queries"].values():
            d = rec["modalities"].get(m)
            if isinstance(d, dict):
                f1s.append(d["f1"])
                prec.append(d["precision"])
                rec_.append(d["recall"])
                times.append(d["time_s"]["median"])
        summary[m] = {"f1": _agg(f1s), "precision": _agg(prec), "recall": _agg(rec_), "time_s": _agg(times)}
    results["summary"] = summary

    pathlib.Path(args.out).write_text(json.dumps(results, ensure_ascii=False, indent=1), encoding="utf-8")
    for m in ("A", "B"):
        print(m, json.dumps(summary[m], ensure_ascii=False))
    for rec in results["queries"].values():
        for m in ("A", "B"):
            d = rec["modalities"].get(m)
            if isinstance(d, dict):
                print(f"{rec['id']} {m} P={d['precision']} R={d['recall']} F1={d['f1']} miss={d['mandatory_missing']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())