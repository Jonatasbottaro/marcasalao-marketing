#!/usr/bin/env python3
"""Read-only documentation validator for the Marca Salao Marketing repository.

Created by AUD-01 (MS-DOC-1001) and decoupled from fixed PRs, SHAs, dates,
mission IDs and document counts by AUD-01.1 (MS-DOC-1002). This script only
reads the target repository and runs read-only local git commands. It never
edits files, renders media, calls external services, runs test suites or writes
caches/artifacts.

Permanent checks:
- mandatory documentation entry points exist and are not empty;
- continuity protocol is referenced from IDE instructions and hubs;
- path-sensitive consumers are kept in place;
- relative Markdown links in first-party versioned Markdown files resolve;
- live zones have no machine-specific absolute paths, obvious secrets or
  ``execution-state.json`` used as a resume command;
- MAPA-DOCUMENTAL integrity: unique numbered sections, all eight classes,
  count table matching the classified appendix, and every first-party ``.md``
  classified exactly once;
- source/derived graph from DOCUMENTACAO.md section 1 without cycles;
- mission registry (GESTAO-DE-MISSOES.md section 3) uses valid states, has no
  conflicting duplicate rows and is not contradicted by a live document that
  presents a non-running mission as running/current.

Historical exemptions:
- documents classified HISTORICO/DESATUALIZADO/CONFLITANTE/DUPLICADO are not
  treated as live state;
- an optional generic marker ``<!-- FIM-DO-ESTADO-VIGENTE -->`` (any HTML
  comment containing ``FIM-DO-ESTADO-VIGENTE``) cuts the live zone: text after
  it is historical. The marker is not required.

Usage:
    python tools/validate_docs.py [--json] [--root PATH]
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
LIVE_MARKER_RE = re.compile(r"<!--[^>]*FIM-DO-ESTADO-VIGENTE[^>]*-->")
ALLOWED_MISSION_STATES = {
    "EM_EXECUCAO",
    "PARCIAL_LOCAL",
    "VERIFICACAO_PARCIAL",
    "AUDITORIA_CONCLUIDA",
    "ENCERRADA",
    "RECOMENDADA",
    "BLOQUEADA",
    "SUBSTITUIDA",
}

MANDATORY_DOCS = (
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
REFERENCE_SCOPE_EXTRA = {
    "docs/INICIO-AQUI.md",
    "docs/contexto/PROVA-RETOMADA-AUD-01.md",
}

FENCE_RE = re.compile(r"```.*?```", re.S)
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\n]+)\)")
SCHEME_RE = re.compile(r"^(?:[a-zA-Z][a-zA-Z0-9+.-]*:|//)")
ABSOLUTE_MACHINE_RE = re.compile(r"(?<![<A-Za-z])[A-Za-z]:[/\\][A-Za-z0-9_.-]+")
SECRET_RE = re.compile(
    r"(?:ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk-[A-Za-z0-9]{20,}|"
    r"AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----)"
)
EXEC_STATE_RESUME_RE = re.compile(
    r"(?:execution-state\.json[^\n]{0,80}(?:retomar|retomada|pr[oó]xima a[cç][aã]o|ponto de retomada)|"
    r"(?:retomar|retomada|pr[oó]xima a[cç][aã]o|ponto de retomada)[^\n]{0,80}execution-state\.json)",
    re.I,
)
ACTIVE_CLAIM_RE = re.compile(
    r"(?:\bEM_EXECUCAO\b|\bem\s+execu[cç][aã]o\b|\bem\s+andamento\b|"
    r"\bmiss[aã]o\s+atual\b|\bmiss[aã]o\s+ativa\b)",
    re.I,
)
MISSION_ROW_RE = re.compile(
    r"^\|\s*(?P<mission>[^|]+?)\s*\|\s*`?(?P<state>[A-Z_]+)`?\s*\|\s*(?P<rest>.*)\|\s*$"
)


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


def _is_excluded_markdown(rel: str) -> bool:
    if rel.startswith((".git/", ".agents/", ".workspace/worktrees/")):
        return True
    if rel.startswith(".workspace/"):
        return not rel.startswith(".workspace/devlogs/")
    return "/node_modules/" in rel or "/dist/" in rel


def first_party_markdown(root: Path) -> tuple[list[str], str]:
    """List own Markdown files, falling back to a walk for synthetic roots."""
    root_resolved = root.resolve()
    code, out, _ = run_git(root, ["rev-parse", "--show-toplevel"])
    git_ok = False
    if code == 0 and out.strip():
        try:
            git_ok = Path(out.strip()).resolve() == root_resolved
        except OSError:
            git_ok = False
    if git_ok:
        code, out, err = run_git(
            root, ["ls-files", "--cached", "--others", "--exclude-standard", "*.md"]
        )
        if code == 0:
            files = sorted({line.strip() for line in out.splitlines() if line.strip()})
            files = [f for f in files if not _is_excluded_markdown(f)]
            return files, "git ls-files"
    else:
        err = "root is not a git worktree top-level; using fallback walk"
    files = []
    for path in root.rglob("*.md"):
        rel = path.relative_to(root).as_posix()
        if _is_excluded_markdown(rel):
            continue
        files.append(rel)
    return sorted(set(files)), f"fallback-walk: {err.strip()}"


def strip_fenced_code(text: str) -> str:
    return FENCE_RE.sub("", text)


def parse_map(map_text: str) -> tuple[dict[str, str], dict[str, int], dict[str, int], str]:
    appendix_idx = map_text.find("## Apêndice A")
    if appendix_idx < 0:
        appendix_idx = map_text.find("## Apendice A")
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
    sec19_start = map_text.find("## 19.")
    if sec19_start >= 0 and appendix_idx > sec19_start:
        sec19 = map_text[sec19_start:appendix_idx]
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
    return rows, declared, counts, ",".join(duplicates)


def live_text(rel: str, text: str) -> str:
    """Return the live/current portion of a document, excluding history."""
    marker = LIVE_MARKER_RE.search(text)
    if marker:
        return text[: marker.start()]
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


def parse_mission_registry(gestao_text: str) -> tuple[list[dict], list[str]]:
    """Parse the mission rows of GESTAO-DE-MISSOES.md section 3."""
    errors: list[str] = []
    sec3 = ""
    m = re.search(r"^##\s+3\..*$", gestao_text, flags=re.M)
    if m:
        rest = gestao_text[m.end():]
        m4 = re.search(r"^##\s+4\..*$", rest, flags=re.M)
        sec3 = rest[: m4.start()] if m4 else rest
    else:
        errors.append("secao 3 nao encontrada")
        return [], errors
    rows: list[dict] = []
    for line in sec3.splitlines():
        if not line.lstrip().startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 2:
            continue
        mission_cell = cells[0]
        state_cell = cells[1]
        if not mission_cell or mission_cell.lower().startswith("miss") or set(mission_cell) <= {"-", ":", " "}:
            continue
        state = state_cell.strip("`* ").upper()
        mission = mission_cell.strip("`* ").strip()
        if not state or not mission:
            continue
        base = re.sub(r"\s*\([^)]*\)\s*$", "", mission).strip()
        rows.append(
            {
                "mission": mission,
                "base": base or mission,
                "state": state,
                "line": line,
            }
        )
    if not rows:
        errors.append("nenhuma linha de missao encontrada na secao 3")
    return rows, errors


def _mission_patterns(mission: dict) -> list[re.Pattern]:
    patterns = []
    for label in {mission["mission"], mission["base"]}:
        escaped = re.escape(label.strip())
        escaped = escaped.replace(r"\ ", r"\s+")
        patterns.append(
            re.compile(
                rf"(?<![A-Za-z0-9_.-]){escaped}(?![A-Za-z0-9_.-])",
                re.I,
            )
        )
    return patterns


def validate(root: Path) -> Report:
    root = root.resolve()
    report = Report()
    files, source = first_party_markdown(root)
    report.stats["markdown_files"] = len(files)
    report.stats["markdown_source"] = source
    report.check("own-markdown-files", len(files) > 0, f"{len(files)} files via {source}")

    # 1. Mandatory entry points, non-empty.
    missing_entries = []
    empty_entries = []
    for rel in MANDATORY_DOCS:
        path = root / rel
        if not path.is_file():
            missing_entries.append(rel)
        elif path.stat().st_size < 80:
            empty_entries.append(rel)
    report.check("mandatory-docs-exist", not missing_entries, ", ".join(missing_entries))
    report.check("mandatory-docs-non-empty", not empty_entries, ", ".join(empty_entries))

    # 2. Continuity referenced from IDE instructions and hubs.
    missing_refs = []
    for rel in CONTINUITY_REFERENCES:
        path = root / rel
        text = path.read_text(encoding="utf-8", errors="replace") if path.is_file() else ""
        if "CONTINUIDADE-ENTRE-IDES.md" not in text:
            missing_refs.append(rel)
    report.check("continuity-referenced", not missing_refs, ", ".join(missing_refs))

    # 3. Path dependency consumers kept in place.
    missing_deps = [rel for rel in PATH_DEPENDENCIES if not (root / rel).exists()]
    report.check("path-dependencies-exist", not missing_deps, ", ".join(missing_deps))

    # 4. Map integrity, classes and full coverage.
    map_path = root / "docs/governanca/MAPA-DOCUMENTAL.md"
    map_text = map_path.read_text(encoding="utf-8", errors="replace") if map_path.is_file() else ""
    rows, declared, counts, duplicates = parse_map(map_text)
    report.check("map-no-duplicate-doc-rows", not duplicates, duplicates)
    bad_class_rows = {p: c for p, c in rows.items() if c not in CLASSES}
    report.check("map-valid-classes", not bad_class_rows, str(list(bad_class_rows.items())[:8]))
    expected_sets = set(files)
    map_sets = set(rows)
    missing_in_map = sorted(expected_sets - map_sets)
    extra_in_map = sorted(map_sets - expected_sets)
    report.check("map-covers-all-own-markdown", not missing_in_map, ", ".join(missing_in_map[:12]))
    report.check("map-no-unknown-markdown", not extra_in_map, ", ".join(extra_in_map[:12]))
    report.check(
        "map-all-classes-defined",
        set(declared) >= set(CLASSES),
        f"declared={sorted(declared)}",
    )
    report.stats["classes_declared"] = sorted(declared)
    report.stats["classes_used"] = sorted(set(rows.values()))
    expected_counts = Counter(rows.values())
    count_mismatches = {
        cls: (counts.get(cls), expected_counts.get(cls, 0))
        for cls in CLASSES
        if counts.get(cls) != expected_counts.get(cls, 0)
    }
    report.check("map-counts-match-appendix", not count_mismatches, str(count_mismatches))
    total_rows = sum(expected_counts.values())
    report.stats["map_total"] = total_rows
    report.stats["map_counts"] = dict(sorted(expected_counts.items()))
    report.check("map-total-matches-files", total_rows == len(files), f"map={total_rows} files={len(files)}")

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
                candidate = (root / target_path.lstrip("/")).resolve()
            else:
                candidate = (path.parent / target_path).resolve()
            checked_links += 1
            try:
                candidate.relative_to(root)
            except ValueError:
                missing_links.append(f"{rel} -> {target} (fora da raiz)")
                continue
            if not candidate.exists():
                missing_links.append(f"{rel} -> {target}")
    report.stats["links_checked"] = checked_links
    report.check("internal-markdown-links", not missing_links, "; ".join(missing_links[:15]))

    # 6. Live zones: machine paths, secrets, execution-state resume command.
    machine_hits: list[str] = []
    secret_hits: list[str] = []
    exec_state_hits: list[str] = []
    live_docs_checked = 0
    live_zones: dict[str, str] = {}
    for rel in files:
        cls = rows.get(rel, "COMPLEMENTAR")
        if cls in HISTORICAL_CLASSES:
            continue
        path = root / rel
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        zone = live_text(rel, text)
        live_zones[rel] = zone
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
            if EXEC_STATE_RESUME_RE.search(line) and not is_negated(line):
                exec_state_hits.append(f"{rel}:{lineno} execution-state como retomada")
    report.stats["live_docs_checked"] = live_docs_checked
    report.check("live-no-machine-paths", not machine_hits, "; ".join(machine_hits[:15]))
    report.check("live-no-secrets", not secret_hits, "; ".join(secret_hits[:15]))
    report.check("live-no-execution-state-resume", not exec_state_hits, "; ".join(exec_state_hits[:15]))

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
        if cls in HISTORICAL_CLASSES or not (cls == "CANONICO" or rel in REFERENCE_SCOPE_EXTRA):
            continue
        path = root / rel
        if not path.is_file():
            continue
        zone = live_zones.get(rel, live_text(rel, path.read_text(encoding="utf-8", errors="replace")))
        for line in zone.splitlines():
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
    policy_path = root / "docs/governanca/DOCUMENTACAO.md"
    doc_policy = policy_path.read_text(encoding="utf-8", errors="replace") if policy_path.is_file() else ""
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

    # 9. Mission registry: valid states, no conflicts, no closed mission
    #    presented as active in the registry itself or in live documents.
    gestao_rel = "docs/governanca/GESTAO-DE-MISSOES.md"
    gestao_text = live_zones.get(gestao_rel, "")
    mission_rows, registry_errors = parse_mission_registry(gestao_text)
    report.stats["missions_registered"] = len(mission_rows)
    bad_states = [
        f"{m['mission']}={m['state']}"
        for m in mission_rows
        if m["state"] not in ALLOWED_MISSION_STATES
    ]
    report.check(
        "mission-registry-valid-states",
        not registry_errors and not bad_states,
        "; ".join(registry_errors + bad_states),
    )
    seen_missions: dict[str, str] = {}
    mission_conflicts: list[str] = []
    for m in mission_rows:
        key = m["mission"].casefold()
        if key in seen_missions and seen_missions[key] != m["state"]:
            mission_conflicts.append(f"{m['mission']}: {seen_missions[key]} vs {m['state']}")
        seen_missions[key] = m["state"]
    report.check("mission-registry-no-conflicts", not mission_conflicts, "; ".join(mission_conflicts))

    active_contradictions: list[str] = []
    for m in mission_rows:
        if m["state"] == "EM_EXECUCAO":
            continue
        # Registry row must not describe a non-running mission as running.
        if ACTIVE_CLAIM_RE.search(m["line"]) and not is_negated(m["line"]):
            active_contradictions.append(
                f"{gestao_rel}: linha de {m['mission']} ({m['state']}) sugere missao em execucao"
            )
        patterns = _mission_patterns(m)
        for rel, zone in live_zones.items():
            if rel == gestao_rel:
                continue
            for lineno, line in enumerate(zone.splitlines(), 1):
                if not ACTIVE_CLAIM_RE.search(line) or is_negated(line):
                    continue
                if any(p.search(line) for p in patterns):
                    active_contradictions.append(
                        f"{rel}:{lineno} apresenta {m['mission']} ({m['state']}) como ativa/em execucao"
                    )
    report.check(
        "live-closed-missions-not-active",
        not active_contradictions,
        "; ".join(active_contradictions[:15]),
    )

    return report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Read-only documentation validator")
    parser.add_argument("--json", action="store_true", help="print JSON report")
    parser.add_argument(
        "--root",
        default=None,
        help="repository root to validate (default: parent of tools/)",
    )
    args = parser.parse_args(argv)
    root = Path(args.root).resolve() if args.root else Path(__file__).resolve().parents[1]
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
        print(
            "markdown files:", report.stats.get("markdown_files"),
            "| map rows:", report.stats.get("map_total"),
            "| links checked:", report.stats.get("links_checked"),
            "| live docs:", report.stats.get("live_docs_checked"),
        )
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
