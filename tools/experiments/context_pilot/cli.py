"""CLI do piloto experimental de contexto (AUD-02.4B).

Uso:
  python -m tools.experiments.context_pilot.cli build  --root <RAIZ> --db <indice.db> [--manifest m.json] [--sha SHA]
  python -m tools.experiments.context_pilot.cli update --root <RAIZ> --db <indice.db> [--manifest m.json]
  python -m tools.experiments.context_pilot.cli query  --db <indice.db> "texto" [--limit 10] [--any] [--class CANONICO] [--json]
  python -m tools.experiments.context_pilot.cli stats  --db <indice.db> [--json]
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from .indexer import build_cmd, query_cmd, stats_cmd, update_cmd


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="context_pilot", description="Piloto experimental FTS5 (AUD-02.4B)")
    sub = parser.add_subparsers(dest="cmd", required=True)

    for name in ("build", "update"):
        p = sub.add_parser(name)
        p.add_argument("--root", required=True)
        p.add_argument("--db", required=True)
        p.add_argument("--manifest")
        p.add_argument("--sha", default="")
        p.add_argument("--json", action="store_true")

    q = sub.add_parser("query")
    q.add_argument("--db", required=True)
    q.add_argument("text")
    q.add_argument("--limit", type=int, default=10)
    q.add_argument("--any", action="store_true")
    q.add_argument("--class", dest="doc_class")
    q.add_argument("--json", action="store_true")

    s = sub.add_parser("stats")
    s.add_argument("--db", required=True)
    s.add_argument("--json", action="store_true")

    args = parser.parse_args(argv)

    if args.cmd in ("build", "update"):
        fn = build_cmd if args.cmd == "build" else update_cmd
        result = fn(Path(args.root), Path(args.db), Path(args.manifest) if args.manifest else None, args.sha)
        if args.json:
            print(json.dumps(result, ensure_ascii=False, indent=1))
        else:
            print(result)
        return 0
    if args.cmd == "query":
        rows = query_cmd(Path(args.db), args.text, limit=args.limit, mode="any" if args.any else "all", doc_class=args.doc_class)
        if args.json:
            print(json.dumps(rows, ensure_ascii=False, indent=1))
        else:
            for r in rows:
                print(f"[{r['score']:.2f}] {r['path']} § {r['section']} ({r['doc_class']})")
                print(f"    {r['snippet']}")
        return 0
    if args.cmd == "stats":
        st = stats_cmd(Path(args.db))
        print(json.dumps(st, ensure_ascii=False, indent=1) if args.json else st)
        return 0
    return 2


if __name__ == "__main__":
    raise SystemExit(main())