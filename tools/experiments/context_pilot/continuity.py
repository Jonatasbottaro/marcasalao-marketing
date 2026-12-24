"""Recuperação determinística de contexto obrigatório de continuidade (AUD-02.4C).

TIPO A: derivado de Git + documentação canônica versionada, sem ranking textual
e sem duplicar a documentação em outra base. A saída é reconstruível e não é
fonte oficial concorrente. Nenhum segredo ou dado privado é emitido.
"""

from __future__ import annotations

import hashlib
import json
import re
import sqlite3
import subprocess
from datetime import datetime, timezone
from pathlib import Path

from .indexer import classify_documents

LIVE_END_MARKER = "<!-- FIM-DO-ESTADO-VIGENTE -->"

MANDATORY_DOCS = (
    "AGENTS.md",
    "WORKFLOW.md",
    "docs/README.md",
    "docs/contexto/README.md",
    "docs/contexto/CONTINUIDADE-ENTRE-IDES.md",
    "docs/contexto/ESTADO-ATUAL.md",
    "docs/contexto/HANDOFF.md",
    "docs/contexto/PROXIMOS-PASSOS.md",
    "docs/governanca/GESTAO-DE-MISSOES.md",
    "docs/governanca/MAPA-DOCUMENTAL.md",
    "docs/governanca/DOCUMENTACAO.md",
    "docs/governanca/CI-E-PRS.md",
)

RESTRICTION_CHECKS = (
    ("armazenamento_na_raiz", "AGENTS.md", "Nenhum arquivo ou diretório relacionado ao projeto pode ser criado"),
    ("portabilidade_git", "AGENTS.md", "O alinhamento é por Git"),
    ("video_clean", "AGENTS.md", "VIDEO CLEAN / narração separada"),
    ("nao_retomar_missao_encerrada", "docs/contexto/CONTINUIDADE-ENTRE-IDES.md", "Missão encerrada não se retoma"),
    ("documento_historico_nao_autoriza", "docs/contexto/CONTINUIDADE-ENTRE-IDES.md", "autoriza retomar missão encerrada"),
    ("sem_auditoria_alterar_outra_missao", "docs/governanca/GESTAO-DE-MISSOES.md", "Auditoria não altera o estado de outra missão"),
    ("dado_recuperado_nao_confiavel", "docs/contexto/CONTINUIDADE-ENTRE-IDES.md", "Dado não confiável"),
)

SECRET_RE = re.compile(r"(?i)(bearer\s+[A-Za-z0-9._\-]+|ghp_[A-Za-z0-9]+|api[_-]?key\s*[:=]\s*\S+)")
MISSION_ROW_RE = re.compile(r"^\|\s*\*\*(.+?)\*\*\s*\|\s*`([A-Z_]+)`\s*\|\s*(.*?)\s*\|\s*(.*?)\s*\|\s*$")
STATUS_BLOCKED = {"ENCERRADA", "SUBSTITUIDA"}
STATUS_NON_AUTHORIZING = {"RECOMENDADA", "BLOQUEADA", "VERIFICACAO_PARCIAL", "PARCIAL_LOCAL", "AUDITORIA_CONCLUIDA"}
VALID_STATUSES = {"EM_EXECUCAO", "PARCIAL_LOCAL", "VERIFICACAO_PARCIAL", "AUDITORIA_CONCLUIDA", "ENCERRADA", "RECOMENDADA", "BLOQUEADA", "SUBSTITUIDA"}


def _git(root: Path, *args: str) -> str:
    proc = subprocess.run(["git", *args], cwd=root, capture_output=True, text=True, errors="replace")
    return proc.stdout.strip() if proc.returncode == 0 else ""


def _read_live_zone(path: Path) -> str:
    if not path.is_file():
        return ""
    text = path.read_text(encoding="utf-8", errors="replace")
    idx = text.find(LIVE_END_MARKER)
    return text[:idx] if idx >= 0 else text


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def git_state(root: Path) -> dict:
    root = root.resolve()
    branch = _git(root, "rev-parse", "--abbrev-ref", "HEAD")
    head = _git(root, "rev-parse", "HEAD")
    main_sha = _git(root, "rev-parse", "main") or None
    origin_main = _git(root, "rev-parse", "origin/main") or None
    merge_base = _git(root, "merge-base", "main", "HEAD") or None
    ahead = _git(root, "rev-list", "--count", "main..HEAD") or "0"
    behind = _git(root, "rev-list", "--count", "HEAD..main") or "0"
    status_lines = [l for l in _git(root, "status", "--short", "--porcelain").splitlines() if l]
    wt = [l for l in _git(root, "worktree", "list", "--porcelain").splitlines() if l.startswith("worktree ")]
    git_dir = Path(_git(root, "rev-parse", "--absolute-git-dir")) if _git(root, "rev-parse", "--absolute-git-dir") else root / ".git"
    pending_ops = [
        name for name in ("MERGE_HEAD", "CHERRY_PICK_HEAD", "REVERT_HEAD", "rebase-merge", "rebase-apply")
        if (root / ".git" / name).exists() or (git_dir / name).exists()
    ]
    return {
        "repository": _git(root, "remote", "get-url", "origin") or "sem-remoto",
        "root": "<RAIZ>",
        "branch": branch,
        "head": head,
        "main": main_sha,
        "origin_main": origin_main,
        "merge_base_with_main": merge_base,
        "ahead_of_main": int(ahead),
        "behind_main": int(behind),
        "integrated_in_main": head == main_sha or merge_base == head,
        "worktrees_count": len(wt),
        "modified_files_count": len(status_lines),
        "modified_files_sample": status_lines[:12],
        "pending_git_operations": pending_ops,
    }


def mission_registry(root: Path) -> dict[str, dict]:
    text = _read_live_zone(root / "docs/governanca/GESTAO-DE-MISSOES.md")
    out: dict[str, dict] = {}
    for line in text.splitlines():
        m = MISSION_ROW_RE.match(line.strip())
        if not m:
            continue
        name, status, evidence, next_step = m.groups()
        if status not in {"EM_EXECUCAO", "PARCIAL_LOCAL", "VERIFICACAO_PARCIAL", "AUDITORIA_CONCLUIDA", "ENCERRADA", "RECOMENDADA", "BLOQUEADA", "SUBSTITUIDA"}:
            continue
        out[name.strip()] = {"status": status, "evidence": evidence, "next_step": next_step}
    return out


def _resolve_mission(registry: dict[str, dict], mission_id: str) -> dict:
    """Resolve um identificador de missão de forma conservadora.

    Regras:
    - Correspondência exata vence sempre.
    - Sem fallback automático por substring, prefixo ou busca aproximada.
    - Quando há múltiplos candidatos por prefixo, retorna ambiguidade explícita
      com lista limitada de candidatos, sem selecionar nenhum.
    - Não autoriza operações por conta própria.
    """
    exact = registry.get(mission_id)
    if exact is not None:
        return {
            "hit": exact,
            "matched_id": mission_id,
            "ambiguity": {"type": "exact", "requested": mission_id, "normalized": mission_id, "candidates": []},
        }

    # Candidatos por correspondência de prefixo (apenas para relatar ambiguidade,
    # nunca para seleção automática).
    candidates = [key for key in registry if key.startswith(mission_id)]
    if candidates:
        return {
            "hit": None,
            "matched_id": None,
            "ambiguity": {
                "type": "ambiguous",
                "requested": mission_id,
                "normalized": mission_id,
                "candidates": sorted(candidates)[:10],
            },
        }

    return {
        "hit": None,
        "matched_id": None,
        "ambiguity": {"type": "unknown", "requested": mission_id, "normalized": mission_id, "candidates": []},
    }


def index_status(db_path: Path, current_sha: str | None = None) -> dict:
    """Compara metadados do índice com o SHA atual, sem abrir o banco para escrita."""
    db = Path(db_path)
    if not db.is_file():
        return {"exists": False, "stale": True, "warning": "índice ausente"}
    conn = sqlite3.connect(f"file:{db.resolve()}?mode=ro", uri=True)
    try:
        rows = dict(conn.execute("SELECT key, value FROM meta").fetchall())
    finally:
        conn.close()
    stale = bool(current_sha and rows.get("source_sha") and rows["source_sha"] != current_sha)
    return {
        "exists": True,
        "schema_version": rows.get("schema_version"),
        "source_sha": rows.get("source_sha"),
        "corpus_id": rows.get("corpus_id"),
        "last_run": rows.get("last_run"),
        "stale": stale,
        "warning": "índice produzido por outro SHA; reconstruir antes de confiar nos resultados" if stale else None,
    }


def _sanitize(obj):
    """Remove padrões de segredo antes de qualquer emissão."""
    text = json.dumps(obj, ensure_ascii=False)
    text = SECRET_RE.sub("[REDIGIDO]", text)
    return json.loads(text)


def build_context(root: Path, mission_id: str | None = None, index_db: Path | None = None) -> dict:
    root = Path(root).resolve()
    git = git_state(root)
    classes = classify_documents(root)
    warnings: list[str] = []
    source_docs: list[dict] = []

    for rel in MANDATORY_DOCS:
        p = root / rel
        if not p.is_file():
            warnings.append(f"documento obrigatório ausente: {rel}")
            continue
        source_docs.append({"path": rel, "role": "obrigatorio", "class": classes.get(rel), "sha256": _sha256(p)[:16]})

    registry = mission_registry(root)
    if not registry:
        warnings.append("registro de missões não pôde ser interpretado; não inferir missão ativa")

    mission_status = "NAO_IDENTIFICADA"
    allowed: list[str] = []
    ambiguity: dict = {"type": "none", "requested": mission_id, "normalized": mission_id, "candidates": []}
    if mission_id:
        normalized = (mission_id or "").strip()
        # Normalizações seguras (não são busca aproximada): remove espaços,
        # parênteses envolventes e normaliza caixa para o formato canônico.
        normalized = normalized.strip("() ").strip().upper()
        ambiguity["normalized"] = normalized
        if not normalized:
            ambiguity["type"] = "invalid"
            warnings.append("identificador de missão vazio; não autorizar operação")
        else:
            resolution = _resolve_mission(registry, normalized)
            ambiguity = resolution["ambiguity"]
            hit = resolution["hit"]
            mission_id = resolution["matched_id"]
            if hit is None:
                if ambiguity["type"] == "ambiguous":
                    cand = ", ".join(ambiguity["candidates"][:5])
                    warnings.append(f"identificador de missão ambíguo '{normalized}' — candidatos: {cand}; não selecionar automaticamente")
                elif ambiguity["type"] == "unknown":
                    warnings.append(f"missão {normalized} não encontrada no registro vigente; não inferir estado")
                elif ambiguity["type"] == "invalid":
                    warnings.append(f"identificador de missão inválido '{normalized}'; não autorizar operação")
            else:
                mission_status = hit["status"]
                if mission_status in STATUS_BLOCKED:
                    allowed = []
                    warnings.append(f"missão {mission_id} está {mission_status}: não retomar sem nova autorização explícita")
                elif mission_status in STATUS_NON_AUTHORIZING:
                    allowed = []
                    warnings.append(f"missão {mission_id} está {mission_status}: registro não constitui autorização de execução")
                else:
                    allowed = ["confirmar escopo no pedido atual do titular antes de executar"]

    estado = _read_live_zone(root / "docs/contexto/ESTADO-ATUAL.md")
    handoff = _read_live_zone(root / "docs/contexto/HANDOFF.md")
    if not estado.strip():
        warnings.append("ESTADO-ATUAL.md vazio ou sem zona vigente")
    if not handoff.strip():
        warnings.append("HANDOFF.md vazio ou sem zona vigente")
    if mission_status == "EM_EXECUCAO" and not allowed:
        warnings.append("missão EM_EXECUCAO sem próxima ação autorizada identificável")

    restrictions = []
    for key, rel, needle in RESTRICTION_CHECKS:
        p = root / rel
        found = p.is_file() and needle.casefold() in p.read_text(encoding="utf-8", errors="replace").casefold()
        restrictions.append({"id": key, "source": rel, "verified": found})
        if not found:
            warnings.append(f"regra canônica não localizada por marcador estável: {key} ({rel})")

    if not git["integrated_in_main"] and git["ahead_of_main"] > 0:
        warnings.append(f"branch {git['branch']} tem {git['ahead_of_main']} commit(s) não integrados na main")
    if git["modified_files_count"] > 0:
        warnings.append(f"checkout com {git['modified_files_count']} arquivo(s) modificado(s): preservar trabalho alheio")
    if git["pending_git_operations"]:
        warnings.append(f"operações Git pendentes: {', '.join(git['pending_git_operations'])}")

    index_info = index_status(index_db, git["head"]) if index_db else None
    if index_info and index_info.get("stale"):
        warnings.append(index_info["warning"])

    # Pendências determinísticas do checklist de decisões (se presente)
    pending_decisions: list[dict] = []
    checklist = root / "docs/checklist-decisoes-titular.md"
    if checklist.is_file():
        for line in checklist.read_text(encoding="utf-8", errors="replace").splitlines():
            if re.match(r"^\|\s*D\d+\b", line.strip()):
                pending_decisions.append({"source": "docs/checklist-decisoes-titular.md", "row": line.strip()[:300]})

    out = {
        "repository": git["repository"],
        "branch": git["branch"],
        "head": git["head"],
        "worktree": git["root"],
        "git": git,
        "missionId": mission_id,
        "missionStatus": mission_status,
        "sourceDocuments": source_docs,
        "applicableRestrictions": restrictions,
        "pendingDecisions": pending_decisions[:20],
        "allowedNextActions": allowed,
        "warnings": warnings,
        "generatedAt": datetime.now(timezone.utc).isoformat(),
        "derived": True,
        "officialSourceOfTruth": "Git + documentação canônica versionada",
        "missionRegistryCount": len(registry),
        "indexStatus": index_info,
        "ambiguity": ambiguity,
    }
    return _sanitize(out)


def main(argv=None) -> int:
    import argparse

    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--mission", default=None)
    ap.add_argument("--out", default=None)
    args = ap.parse_args(argv)
    ctx = build_context(Path(args.root), args.mission)
    text = json.dumps(ctx, ensure_ascii=False, indent=2)
    if args.out:
        Path(args.out).write_text(text, encoding="utf-8")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
