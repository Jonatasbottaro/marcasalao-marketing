#!/usr/bin/env python3
"""Read-only documentation validator for the Marca Salao Marketing repository.

Created by AUD-01 (MS-DOC-1001). This script only reads the repository and runs
read-only git commands. It never edits files, renders media, calls external
services, runs test suites or writes caches/artifacts.

Checks:
- relative Markdown links in first-party versioned Markdown files;
- explicit file references in live/canonical zones;
- mandatory entry points and canonical docs;
- no machine-specific absolute paths or obvious secrets in live zones;
- MAPA-DOCUMENTAL integrity: unique numbered sections, all eight classes,
  count table matching the classified appendix, and every first-party `.md`
  classified exactly once;
- source/derived graph from DOCUMENTACAO.md section 1 without cycles;
- stale claims in live zones (PR #80 Draft, PR #79 Draft/unmerged, MASTER 03A
  active, old execution-state resume point, old HF-004 continuity as current);
- historical exemptions: documents classified HISTORICO/DESATUALIZADO/
  CONFLITANTE/DUPLICADO and text after AUD-01: FIM-DO-ESTADO-VIGENTE are not
  treated as live state.

Usage:
    python tools/validate_docs.py [--json]
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import unquote

CLASSES = (
    "CANONICO",
    "COMPLEMENTAR",
    "HISTORICO",
    "DESATUALIZADO",
    "DUPLICADO",
    "CONFLITANTE",
    "REFERENCIA_TECNICA",
    "PENDENTE_DE_REVISAO",
)
HISTORICAL_CLASSES = {"HISTORICO", "DESATUALIZADO", "CONFLITANTE", "DUPLICADO"}
LIVE_MARKER = "AUD-01: FIM-DO-ESTADO-VIGENTE"
LIVE_MARKER_COMMENT = "<!-- AUD-01: FIM-DO-ESTADO-VIGENTE -->"

ENTRY_POINTS = (
    "AGENTS.md",
    "CLAUDE.md",
    "README.md",
    "WORKFLOW.md",
    "docs/README.md",
    "docs/INICIO-AQUI.md",
    "docs/contexto/README.md",
    "docs/contexto/ESTADO-ATUAL.md",
    "docs/contexto/HANDOFF.md",
    "docs/contexto/PROXIMOS-PASSOS.md",
    "docs/contexto/CONTINUIDADE-ENTRE-IDES.md",
    "docs/contexto/PROVA-RETOMADA-AUD-01.md",
    "docs/governanca/DOCUMENTACAO.md",
    "docs/governanca/MAPA-DOCUMENTAL.md",
    "docs/governanca/GESTAO-DE-MISSOES.md",
    "docs/governanca/CI-E-PRS.md",
    "docs/designs/README.md",
    "docs/designs/SITEMAP.md",
    "docs/designs/GUIA-EGM.md",
)
CANONICAL_EXPECTED = {
    "AGENTS.md": "CANONICO",
    "CLAUDE.md": "CANONICO",
    "README.md": "CANONICO",
    "WORKFLOW.md": "CANONICO",
    "docs/README.md": "CANONICO",
    "docs/contexto/README.md": "CANONICO",
    "docs/contexto/ESTADO-ATUAL.md": "CANONICO",
    "docs/contexto/HANDOFF.md": "CANONICO",
    "docs/contexto/PROXIMOS-PASSOS.md": "CANONICO",
    "docs/contexto/CONTINUIDADE-ENTRE-IDES.md": "CANONICO",
    "docs/governanca/DOCUMENTACAO.md": "CANONICO",
    "docs/governanca/MAPA-DOCUMENTAL.md": "CANONICO",
    "docs/governanca/GESTAO-DE-MISSOES.md": "CANONICO",
    "docs/governanca/CI-E-PRS.md": "CANONICO",
    "docs/designs/README.md": "CANONICO",
    "docs/designs/SITEMAP.md": "CANONICO",
    "docs/designs/GUIA-EGM.md": "CANONICO",
}
CONTINUITY_REFERENCES = (
    "AGENTS.md",
    "CLAUDE.md",
    "README.md",
    "WORKFLOW.md",
    "docs/README.md",
    "docs/INICIO-AQUI.md",
    "docs/contexto/README.md",
    "docs/governanca/DOCUMENTACAO.md",
)
PATH_DEPENDENCIES = (
    "contexto_projeto.md",
    "05-review-portal/README.md",
    "docs/rastreio-utm.md",
    "docs/analytics-utm-playbook.md",
    "docs/planejamento/TEMPORAL-01-piloto-de-orquestracao.md",
    "AGENTS.md",
    "CLAUDE.md",
    "docs/designs/README.md",
    "docs/designs/SITEMAP.md",
    "docs/designs/GUIA-EGM.md",
)
# Live-state/hub docs checked for machine-specific absolute paths. AGENTS.md is
# intentionally excluded: its storage rule preserves historical illustrative
# examples (e.g. C:/Marketing) as part of the rule text itself.
REFERENCE_SCOPE_EXTRA = {
    "docs/INICIO-AQUI.md",
    "docs/contexto/PROVA-RETOMADA-AUD-01.md",
}
MACHINE_PATH_SCOPE = {
    "CLAUDE.md",
    "README.md",
    "WORKFLOW.md",
    "docs/README.md",
    "docs/INICIO-AQUI.md",
    "docs/contexto/README.md",
    "docs/contexto/ESTADO-ATUAL.md",
    "docs/contexto/HANDOFF.md",
    "docs/contexto/PROXIMOS-PASSOS.md",
    "docs/contexto/CONTINUIDADE-ENTRE-IDES.md",
    "docs/contexto/PROVA-RETOMADA-AUD-01.md",
    "docs/governanca/DOCUMENTACAO.md",
    "docs/governanca/MAPA-DOCUMENTAL.md",
    "docs/governanca/GESTAO-DE-MISSOES.md",
    "docs/governanca/CI-E-PRS.md",
}

FENCE_RE = re.compile(r"```.*?```", re.S)
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\n]+)\)")
SCHEME_RE = re.compile(r"^(?:[a-zA-Z][a-zA-Z0-9+.-]*:|//)")
ABSOLUTE_MACHINE_RE = re.compile(r"(?<![<A-Za-z])[A-Za-z]:[/\\][A-Za-z0-9_.-]+")
SECRET_RE = re.compile(
    r"(?:ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk-[A-Za-z0-9]{20,}|"
    r"AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----)"
)
EXPECTED_CLASS_HEADERS = {
    "docs/contexto/CONTINUIDADE-ENTRE-IDES.md",
    "docs/governanca/GESTAO-DE-MISSOES.md",
}


class Report:
    def __init__(self) -> None:
        self.checks: list[dict] = []
        self.failures: list[str] = []
        self.warnings: list[str] = []
        self.stats: dict = {}

    def check(self, name: str, ok: bool, detail: str = "") -> None:
        self.checks.append({"name": name, "ok": bool(ok), "detail": detail})
        if not ok:
            self.failures.append(f"[{name}] {detail}" if detail else f"[{name}] failed")


def run_git(root: Path, args: list[str]) -> tuple[int, str, str]:
    try:
        proc = subprocess.run(
            ["git", "-C", str(root), *args],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            check=False,
        )
        return proc.returncode, proc.stdout, proc.stderr
    except OSError as exc:  # pragma: no cover - environment without git
        return 1, "", str(exc)


def first_party_markdown(root: Path) -> tuple[list[str], str]:
    code, out, err = run_git(
        root, ["ls-files", "--cached", "--others", "--exclude-standard", "*.md"]
    )
    if code != 0:
        files = []
        for path in root.rglob("*.md"):
            rel = path.relative_to(root).as_posix()
            if rel.startswith((".git/", ".agents/", ".workspace/worktrees/")):
                continue
            if "/node_modules/" in rel or "/dist/" in rel:
                continue
            files.append(rel)
        return sorted(set(files)), f"fallback-walk: {err.strip()}"
    files = sorted(
        {line.strip() for line in out.splitlines() if line.strip()} - set()
    )
    files = [
        f
        for f in files
        if not f.startswith((".agents/", ".workspace/worktrees/", ".workspace/logs/",
                             ".workspace/tmp/", ".workspace/archives/", ".workspace/clones/",
                             ".workspace/tools/", ".workspace/creative-lab/"))
        and "/node_modules/" not in f
        and "/dist/" not in f
    ]
    return files, "git ls-files"


def strip_fenced_code(text: str) -> str:
    return FENCE_RE.sub("", text)


def parse_map(root: Path, map_text: str) -> tuple[dict[str, str], dict[str, int], dict[str, int]]:
    appendix_idx = map_text.find("## Apêndice A")
    appendix = map_text[appendix_idx:] if appendix_idx >= 0 else ""
    rows: dict[str, str] = {}
    duplicates: list[str] = []
    for line in appendix.splitlines():
        match = re.match(r"^\|\s*`([^`]+)`\s*\|\s*`?([A-Z_]+)`?\s*\|", line)
        if not match:
            continue
        path, cls = match.group(1), match.group(2)
        if path in rows:
            duplicates.append(path)
        rows[path] = cls
    declared: dict[str, int] = {}
    counts: dict[str, int] = {}
    sec19 = map_text[map_text.find("## 19."):appendix_idx if appendix_idx >= 0 else None]
    if "### 19.1" in sec19 and "### 19.2" in sec19:
        part1 = sec19.split("### 19.1", 1)[1].split("### 19.2", 1)[0]
        part2 = sec19.split("### 19.2", 1)[1].split("### 19.3", 1)[0]
        for line in part1.splitlines():
            m = re.match(r"^\|\s*`([A-Z_]+)`\s*\|\s*\d+\s*\|", line)
            if m:
                declared[m.group(1)] = 1
        for line in part2.splitlines():
            m = re.match(r"^\|\s*`([A-Z_]+)`\s*\|\s*(\d+)\s*\|", line)
            if m:
                counts[m.group(1)] = int(m.group(2))
    rows["__duplicates__"] = ",".join(duplicates)  # type: ignore[assignment]
    return rows, declared, counts  # type: ignore[return-value]


def live_text(rel: str, text: str) -> str:
    """Return the live/current portion of a document, excluding history."""
    if rel == "docs/governanca/MAPA-DOCUMENTAL.md":
        start = text.find("## 19.")
        if start >= 0:
            # section 19 and appendix are the AUD-01 live inventory; older adendos are history
            return text[start:]
    if LIVE_MARKER_COMMENT in text:
        return text.split(LIVE_MARKER_COMMENT, 1)[0]
    return text


def is_negated(line: str) -> bool:
    low = re.sub(r"[*_`]", "", line).lower()
    return any(
        word in low
        for word in (
            "nao ",
            "não ",
            "nenhum",
            "histor",
            "antig",
            "anterior",
            "superad",
            "menc",
            "registro",
            "deixou",
            "jamais",
            "nao e",
            "não é",
            "valem apenas",
            "apenas para aquelas datas",
            "nao vigente",
            "não vigente",
        )
    )


def validate(root: Path) -> Report:
    report = Report()
    files, source = first_party_markdown(root)
    report.stats["markdown_files"] = len(files)
    report.stats["markdown_source"] = source
    report.check("own-markdown-files", len(files) > 0, f"{len(files)} files via {source}")

    # 1. Mandatory entry points, non-empty.
    missing_entries = []
    empty_entries = []
    for rel in ENTRY_POINTS:
        path = root / rel
        if not path.is_file():
            missing_entries.append(rel)
        elif path.stat().st_size < 80:
            empty_entries.append(rel)
    report.check("entry-points-exist", not missing_entries, ", ".join(missing_entries))
    report.check("entry-points-non-empty", not empty_entries, ", ".join(empty_entries))

    # 2. Continuity referenced from IDE instructions and hubs.
    missing_refs = []
    for rel in CONTINUITY_REFERENCES:
        text = (root / rel).read_text(encoding="utf-8", errors="replace") if (root / rel).is_file() else ""
        if "CONTINUIDADE-ENTRE-IDES.md" not in text:
            missing_refs.append(rel)
    report.check("continuity-referenced", not missing_refs, ", ".join(missing_refs))

    # 3. Path dependency consumers kept in place.
    missing_deps = [rel for rel in PATH_DEPENDENCIES if not (root / rel).exists()]
    report.check("path-dependencies-exist", not missing_deps, ", ".join(missing_deps))

    # 4. Map integrity, classes and full coverage.
    map_path = root / "docs/governanca/MAPA-DOCUMENTAL.md"
    map_text = map_path.read_text(encoding="utf-8", errors="replace")
    rows, declared, counts = parse_map(root, map_text)
    duplicates = rows.pop("__duplicates__", "")
    report.check("map-no-duplicate-doc-rows", not duplicates, duplicates)
    bad_class_rows = {p: c for p, c in rows.items() if c not in CLASSES}
    report.check("map-valid-classes", not bad_class_rows, str(list(bad_class_rows.items())[:8]))
    expected_sets = set(files)
    map_sets = set(rows)
    missing_in_map = sorted(expected_sets - map_sets)
    extra_in_map = sorted(map_sets - expected_sets)
    report.check("map-covers-all-own-markdown", not missing_in_map, ", ".join(missing_in_map[:12]))
    report.check("map-no-unknown-markdown", not extra_in_map, ", ".join(extra_in_map[:12]))
    all_classes_declared = all(cls in rows.values() or cls in CLASSES for cls in CLASSES)
    report.check(
        "map-all-classes-defined",
        set(declared) >= set(CLASSES) and set(CLASSES) <= set(CLASSES),
        f"declared={sorted(declared)}",
    )
    report.stats["classes_declared"] = sorted(declared)
    all_classes_used = sorted(set(rows.values()))
    report.stats["classes_used"] = all_classes_used
    expected_counts = Counter(rows.values())
    count_mismatches = {
        cls: (counts.get(cls), expected_counts.get(cls, 0))
        for cls in CLASSES
        if counts.get(cls) != expected_counts.get(cls, 0)
    }
    report.check(
        "map-counts-match-appendix",
        not count_mismatches,
        str(count_mismatches),
    )
    total_rows = sum(expected_counts.values())
    report.stats["map_total"] = total_rows
    report.stats["map_counts"] = dict(sorted(expected_counts.items()))
    report.check("map-total-positive", total_rows == len(files), f"map={total_rows} files={len(files)}")

    # Duplicate numbered headings in the map.
    headings = re.findall(r"^##\s+(\d+(?:-[A-Z])?)\.", map_text, flags=re.M)
    hcount = Counter(headings)
    dup_headings = sorted(h for h, n in hcount.items() if n > 1)
    report.check("map-unique-numbered-sections", not dup_headings, ", ".join(dup_headings))

    # Canonical docs classification.
    wrong_canon = {
        rel: rows.get(rel) for rel, cls in CANONICAL_EXPECTED.items() if rows.get(rel) != cls
    }
    report.check("canonical-docs-classified", not wrong_canon, str(wrong_canon))

    # 5. Relative Markdown links across all own docs.
    missing_links: list[str] = []
    checked_links = 0
    for rel in files:
        path = root / rel
        if not path.is_file():
            continue
        text = strip_fenced_code(path.read_text(encoding="utf-8", errors="replace"))
        for match in LINK_RE.finditer(text):
            target = match.group(1).strip()
            if not target or target.startswith("#") or SCHEME_RE.match(target):
                continue
            target = target.split()[0].strip("<>")
            target = target.split("#", 1)[0].split("?", 1)[0]
            if not target:
                continue
            target_path = unquote(target)
            if target_path.startswith("/"):
                candidate = root / target_path.lstrip("/")
            else:
                candidate = (path.parent / target_path).resolve()
            checked_links += 1
            try:
                candidate.relative_to(root.resolve())
            except ValueError:
                missing_links.append(f"{rel} -> {target} (fora da raiz)")
                continue
            if not candidate.exists():
                missing_links.append(f"{rel} -> {target}")
    report.stats["links_checked"] = checked_links
    report.check("internal-markdown-links", not missing_links, "; ".join(missing_links[:15]))

    # 6. Live zones: stale claims, machine paths, secrets, historical protocol refs.
    stale_hits: list[str] = []
    machine_hits: list[str] = []
    secret_hits: list[str] = []
    live_protocol_hits: list[str] = []
    live_docs_checked = 0
    pr80_draft_re = re.compile(
        r"(?:PR\s*#?80[^\n]{0,60}(?:\(Draft\)|Draft\b|rascunho|aguardando|revis[aã]o)|"
        r"PR\s+Draft\s*#?80|#80\s*\(Draft\))",
        re.I,
    )
    pr79_draft_re = re.compile(
        r"(?:PR\s*Draft\s*#?79|PR\s*#?79[^\n]{0,60}(?:\(Draft\)|Draft\b|rascunho|aguardando revis|aguarda revis))",
        re.I,
    )
    master03a_active_re = re.compile(
        r"(?:MASTER\s*03A|hf-master-03a)[^\n]{0,80}(?:estado vigente|vigente\b|ativo\b|em execu[cç][aã]o)",
        re.I,
    )
    exec_state_resume_re = re.compile(
        r"(?:execution-state\.json[^\n]{0,80}(?:retomar|retomada|pr[oó]xima a[cç][aã]o|ponto de retomada)|"
        r"(?:retomar|retomada|pr[oó]xima a[cç][aã]o|ponto de retomada)[^\n]{0,80}execution-state\.json)",
        re.I,
    )
    old_base_live_re = re.compile(
        r"(?:Base (?:verificada|deste [ií]ndice|do topo)[^\n]{0,100}dadd54cc[^\n]{0,80}(?:vigente|atual)|"
        r"a se[cç][aã]o vigente [eé] a HF-FIRST-06E)",
        re.I,
    )
    for rel in files:
        cls = rows.get(rel, "COMPLEMENTAR")
        if cls in HISTORICAL_CLASSES:
            continue
        path = root / rel
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        zone = live_text(rel, text)
        live_docs_checked += 1
        for lineno, line in enumerate(zone.splitlines(), 1):
            if (
                rel in MACHINE_PATH_SCOPE
                and ABSOLUTE_MACHINE_RE.search(line)
                and "http://" not in line
                and "https://" not in line
            ):
                machine_hits.append(f"{rel}:{lineno}")
            if SECRET_RE.search(line):
                secret_hits.append(f"{rel}:{lineno}")
            if old_base_live_re.search(line) and not is_negated(line):
                stale_hits.append(f"{rel}:{lineno} base antiga como vigente")
            if pr80_draft_re.search(line) and not is_negated(line):
                stale_hits.append(f"{rel}:{lineno} PR #80 como Draft/pendente")
            if pr79_draft_re.search(line) and not is_negated(line):
                stale_hits.append(f"{rel}:{lineno} PR #79 como Draft/pendente")
            if master03a_active_re.search(line) and not is_negated(line):
                stale_hits.append(f"{rel}:{lineno} MASTER 03A ativa/vigente")
            if exec_state_resume_re.search(line) and not is_negated(line):
                stale_hits.append(f"{rel}:{lineno} execution-state como retomada")
            if (
                rel != "docs/governanca/MAPA-DOCUMENTAL.md"
                and any(token in line for token in ("CONTINUIDADE-HF004-OUTRA-IDE", "PROMPT-RETOMADA-HF004"))
                and not is_negated(line)
            ):
                live_protocol_hits.append(f"{rel}:{lineno} protocolo HF-004 sem marca histórica")
    report.stats["live_docs_checked"] = live_docs_checked
    report.check("live-no-stale-claims", not stale_hits, "; ".join(stale_hits[:15]))
    report.check("live-no-machine-paths", not machine_hits, "; ".join(machine_hits[:15]))
    report.check("live-no-secrets", not secret_hits, "; ".join(secret_hits[:15]))
    report.check("live-no-old-protocol-as-current", not live_protocol_hits, "; ".join(live_protocol_hits[:15]))

    # 7. Explicit path-like backticked file references in live/canonical docs.
    # Bare filenames are ambiguous prose (e.g. runtime manifest names in generated
    # pages); only references with a directory separator are treated as repo paths.
    missing_refs_files: list[str] = []
    ref_re = re.compile(
        r"`([A-Za-z0-9_][A-Za-z0-9_./-]*?\.(?:md|py|json|ya?ml|ts|js|mjs|html|css|txt|csv|sh|cmd))`"
    )
    live_ref_targets = 0
    for rel in files:
        cls = rows.get(rel, "COMPLEMENTAR")
        # Operational file-reference check covers canonical docs and the AUD-01
        # entry/proof docs. Technical guides and generated pages keep broad
        # Markdown-link validation but use illustrative/subproject paths here.
        if cls in HISTORICAL_CLASSES or not (cls == "CANONICO" or rel in REFERENCE_SCOPE_EXTRA):
            continue
        path = root / rel
        if not path.is_file():
            continue
        zone = live_text(rel, path.read_text(encoding="utf-8", errors="replace"))
        for line in zone.splitlines():
            # References to a mirror kept in the sibling Salao02 repository are
            # external, and explicitly negated paths ("does not exist") are not
            # missing links.
            if "Salao02" in line or is_negated(line):
                continue
            for match in ref_re.finditer(line):
                target = match.group(1)
                if (
                    "/" not in target
                    or "/node_modules/" in target
                    or target.startswith((".workspace/", ".agents/", "node_modules/", "dist/"))
                    or "*" in target
                    or "<" in target
                    or target.startswith("http")
                ):
                    continue
                candidate = root / target
                if not candidate.exists():
                    candidate = (path.parent / target).resolve()
                if not candidate.exists():
                    # EGM bundle-relative path (e.g. adapters/opencode/install.py).
                    candidate = root / ".agents/plugins/egm" / target
                live_ref_targets += 1
                if not candidate.exists():
                    missing_refs_files.append(f"{rel} -> {target}")
    report.stats["live_file_references"] = live_ref_targets
    report.check("live-referenced-files", not missing_refs_files, "; ".join(missing_refs_files[:15]))

    # 8. Cycles in the source/derived graph declared in DOCUMENTACAO.md section 1.
    doc_policy = (root / "docs/governanca/DOCUMENTACAO.md").read_text(encoding="utf-8", errors="replace")
    graph: dict[str, set[str]] = {}
    sec1 = doc_policy.split("## 1.", 1)[1].split("## 2.", 1)[0] if "## 1." in doc_policy else ""
    path_token = re.compile(r"`([A-Za-z0-9_][A-Za-z0-9_./-]*\.md)`")
    for line in sec1.splitlines():
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 3:
            continue
        sources = path_token.findall(cells[1])
        derived = path_token.findall(cells[2])
        for src in sources:
            for dst in derived:
                graph.setdefault(src, set()).add(dst)
    self_edges = sorted(s for s, ds in graph.items() if s in ds)
    # Detect cycles (DFS).
    cycles: list[str] = []
    state: dict[str, int] = {}

    def visit(node: str, stack: list[str]) -> None:
        state[node] = 1
        stack.append(node)
        for nxt in sorted(graph.get(node, set())):
            if state.get(nxt, 0) == 0:
                visit(nxt, stack)
            elif state.get(nxt) == 1 and len(cycles) < 5:
                idx = stack.index(nxt) if nxt in stack else 0
                cycles.append(" -> ".join(stack[idx:] + [nxt]))
        stack.pop()
        state[node] = 2

    for node in sorted(graph):
        if state.get(node, 0) == 0:
            visit(node, [])
    report.stats["source_graph_nodes"] = len(graph)
    report.check("no-self-source-reference", not self_edges, ", ".join(self_edges))
    report.check("no-circular-source-reference", not cycles, "; ".join(cycles))

    # 9. 12-question simulated proof sanity.
    proof_path = root / "docs/contexto/PROVA-RETOMADA-AUD-01.md"
    proof_ok = False
    if proof_path.is_file():
        proof_text = proof_path.read_text(encoding="utf-8", errors="replace")
        numbered = [int(n) for n in re.findall(r"^\|\s*(\d+)\s*\|", proof_text, flags=re.M)]
        proof_ok = sorted(numbered) == list(range(1, 13)) and "simula" in proof_text.lower()
    report.check("simulated-resume-proof", proof_ok, "12 answers and simulation disclaimer expected")

    return report


def main() -> int:
    parser = argparse.ArgumentParser(description="Read-only documentation validator")
    parser.add_argument("--json", action="store_true", help="print JSON report")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    report = validate(root)
    payload = {
        "ok": not report.failures,
        "root": str(root),
        "stats": report.stats,
        "checks": report.checks,
        "failures": report.failures,
        "warnings": report.warnings,
    }
    if args.json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print("validate_docs (read-only) - root:", root)
        print("markdown files:", report.stats.get("markdown_files"),
              "| map rows:", report.stats.get("map_total"),
              "| links checked:", report.stats.get("links_checked"),
              "| live docs:", report.stats.get("live_docs_checked"))
        print("classes used:", ", ".join(report.stats.get("classes_used", [])))
        for item in report.checks:
            mark = "OK" if item["ok"] else "FAIL"
            detail = f" ({item['detail']})" if (not item["ok"] and item["detail"]) else ""
            print(f"  {mark:4} {item['name']}{detail}")
        if report.failures:
            print("RESULT: FAIL", len(report.failures), "check(s)")
        else:
            print("RESULT: PASS", len(report.checks), "checks")
    return 0 if not report.failures else 1


if __name__ == "__main__":
    sys.exit(main())
