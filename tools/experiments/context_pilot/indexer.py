"""Indexador experimental SQLite FTS5 para documentos versionados (AUD-02.4B).

Princípios:
- somente leitura sobre os documentos;
- lista explícita de arquivos (manifesto), nunca varredura indiscriminada;
- exclusões explícitas de diretórios proibidos;
- índice fora do Git, reconstruível, com versão de esquema e SHA de origem;
- atualização incremental transacional, com recuperação após interrupção;
- consultas parametrizadas, sem execução de comandos.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import sqlite3
import subprocess
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Iterable

SCHEMA_VERSION = 1

EXCLUDED_DIRS = (
    ".git",
    ".workspace",
    ".abacusai",
    ".agents",
    "node_modules",
    "dist",
    "build",
    "__pycache__",
    ".venv",
    "venv",
    ".serena",
)
EXCLUDED_NAME_PATTERNS = (
    re.compile(r"(?i)^\.env"),
    re.compile(r"(?i)(secret|credential|token)s?\."),
    re.compile(r"(?i)\.(png|jpg|jpeg|gif|webp|mp4|mov|mp3|wav|pdf|zip|db|sqlite|sqlite3)$"),
)
MAX_FILE_BYTES = 2_000_000
DEFAULT_INCLUDE_SUFFIX = ".md"

HEADING_RE = re.compile(r"^(#{1,6})\s+(.*)$")
MISSION_RE = re.compile(r"(?:MS-[A-Z]+-\d+|AUD-\d{2}(?:\.\d+[A-Z]?)?|HF-FIRST-[\w.\-]+)")
DATE_RE = re.compile(r"(20\d{2})-(\d{2})-(\d{2})|(20\d{2})-(\d{2})(?!-)")


# --------------------------------------------------------------------------
# Manifesto e corpus
# --------------------------------------------------------------------------
@dataclass
class CorpusManifest:
    corpus_id: str
    source_sha: str
    root: str
    files: list[dict] = field(default_factory=list)

    @classmethod
    def from_dict(cls, data: dict) -> "CorpusManifest":
        return cls(
            corpus_id=data["corpus_id"],
            source_sha=data["source_sha"],
            root=data.get("root", "."),
            files=list(data.get("files", [])),
        )

    def to_dict(self) -> dict:
        return {
            "corpus_id": self.corpus_id,
            "source_sha": self.source_sha,
            "root": self.root,
            "count": len(self.files),
            "files": self.files,
        }


def _is_excluded(rel: str) -> bool:
    parts = rel.replace("\\", "/").split("/")
    if any(p in EXCLUDED_DIRS for p in parts[:-1]) or parts[-1] in EXCLUDED_DIRS:
        return True
    return any(rx.search(parts[-1]) for rx in EXCLUDED_NAME_PATTERNS)


def _tracked_files(root: Path) -> list[str]:
    proc = subprocess.run(
        ["git", "ls-files", "-z"],
        cwd=root,
        capture_output=True,
        check=True,
    )
    return [f for f in proc.stdout.decode("utf-8").split("\0") if f]


def _sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def build_manifest(root: Path, source_sha: str, include_suffix: str = DEFAULT_INCLUDE_SUFFIX) -> CorpusManifest:
    files = []
    for rel in sorted(_tracked_files(root)):
        if not rel.lower().endswith(include_suffix):
            continue
        if _is_excluded(rel):
            continue
        p = root / rel
        if not p.is_file():
            continue
        size = p.stat().st_size
        if size > MAX_FILE_BYTES:
            continue
        files.append({"path": rel, "sha256": _sha256_file(p), "bytes": size})
    seed = json.dumps([[f["path"], f["sha256"]] for f in files], sort_keys=True).encode()
    corpus_id = hashlib.sha256(seed).hexdigest()[:16]
    return CorpusManifest(corpus_id=corpus_id, source_sha=source_sha, root=".", files=files)


# --------------------------------------------------------------------------
# Classificação documental
# --------------------------------------------------------------------------
MAP_ROW_RE = re.compile(r"^\|\s*`([^`]+\.md)`\s*\|\s*([A-Z_]+)\s*\|")


def classify_documents(root: Path) -> dict[str, str]:
    """Lê a classificação oficial do Apêndice A do mapa documental (sem inferir por data)."""
    classes: dict[str, str] = {}
    map_path = root / "docs/governanca/MAPA-DOCUMENTAL.md"
    if not map_path.is_file():
        return classes
    for line in map_path.read_text(encoding="utf-8", errors="replace").splitlines():
        m = MAP_ROW_RE.match(line.strip())
        if m:
            classes[m.group(1)] = m.group(2)
    return classes


def _doc_date(rel: str, text: str) -> str | None:
    m = DATE_RE.search(rel)
    if m:
        return m.group(0)
    m = DATE_RE.search(text[:2000])
    return m.group(0) if m else None


def _mission_ids(rel: str, text: str) -> str:
    ids = sorted(set(MISSION_RE.findall(rel + "\n" + text[:4000])))
    return ",".join(ids)


# --------------------------------------------------------------------------
# Extração de seções
# --------------------------------------------------------------------------
def extract_sections(text: str, rel: str) -> list[dict]:
    lines = text.splitlines()
    title = Path(rel).stem
    sections: list[dict] = []
    current_heading = ""
    buf: list[str] = []
    start = 1

    def flush(end_line: int) -> None:
        body = "\n".join(buf).strip()
        if body:
            sections.append(
                {
                    "heading": current_heading,
                    "body": body,
                    "start_line": start,
                    "end_line": end_line,
                }
            )

    for i, line in enumerate(lines, 1):
        m = HEADING_RE.match(line)
        if m:
            flush(i - 1)
            level = len(m.group(1))
            heading = m.group(2).strip()
            if level == 1 and not title:
                title = heading
            current_heading = heading
            buf = []
            start = i
        else:
            buf.append(line)
    flush(len(lines))
    return sections


# --------------------------------------------------------------------------
# Índice
# --------------------------------------------------------------------------
class ContextIndex:
    def __init__(self, db_path: Path):
        self.db_path = Path(db_path)
        self.conn: sqlite3.Connection | None = None

    def open(self) -> sqlite3.Connection:
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self.conn = sqlite3.connect(str(self.db_path), timeout=30)
        self.conn.row_factory = sqlite3.Row
        self.conn.execute("PRAGMA foreign_keys = ON")
        return self.conn

    def close(self) -> None:
        if self.conn is not None:
            self.conn.close()
            self.conn = None

    def __enter__(self) -> "ContextIndex":
        self.open()
        return self

    def __exit__(self, *exc) -> None:
        self.close()

    def _schema(self) -> None:
        assert self.conn is not None
        self.conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS meta(key TEXT PRIMARY KEY, value TEXT NOT NULL);
            CREATE TABLE IF NOT EXISTS documents(
                path TEXT PRIMARY KEY,
                sha256 TEXT NOT NULL,
                bytes INTEGER NOT NULL,
                chars INTEGER NOT NULL,
                sections INTEGER NOT NULL,
                doc_class TEXT,
                doc_status TEXT,
                mission_ids TEXT,
                doc_date TEXT,
                indexed_at TEXT
            );
            CREATE TABLE IF NOT EXISTS renames(
                at TEXT NOT NULL, old_path TEXT NOT NULL, new_path TEXT NOT NULL, sha256 TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS errors(
                at TEXT NOT NULL, path TEXT NOT NULL, message TEXT NOT NULL
            );
            CREATE VIRTUAL TABLE IF NOT EXISTS docs_fts USING fts5(
                path, title, section, body,
                doc_class UNINDEXED, doc_status UNINDEXED, mission_ids UNINDEXED,
                tokenize = 'unicode61 remove_diacritics 2'
            );
            """
        )

    # -- metadados -------------------------------------------------------
    def _meta(self, key: str) -> str | None:
        assert self.conn is not None
        row = self.conn.execute("SELECT value FROM meta WHERE key=?", (key,)).fetchone()
        return row["value"] if row else None

    def _set_meta(self, key: str, value: str) -> None:
        assert self.conn is not None
        self.conn.execute(
            "INSERT INTO meta(key,value) VALUES(?,?) ON CONFLICT(key) DO UPDATE SET value=excluded.value",
            (key, value),
        )

    def schema_version(self) -> int:
        return int(self._meta("schema_version") or 0)

    # -- construção/atualização -------------------------------------------
    def build(self, root: Path, manifest: CorpusManifest, status_map: dict[str, str] | None = None) -> dict:
        root = Path(root)
        status_map = status_map or {}
        if self.conn is None:
            self.open()
        assert self.conn is not None
        self._schema()
        existing = self._meta("schema_version")
        if existing and int(existing) != SCHEMA_VERSION:
            raise RuntimeError(f"schema incompatível: índice={existing} código={SCHEMA_VERSION}")
        self._set_meta("schema_version", str(SCHEMA_VERSION))
        self._set_meta("source_sha", manifest.source_sha)
        self._set_meta("corpus_id", manifest.corpus_id)
        self._set_meta("last_run", time.strftime("%Y-%m-%dT%H:%M:%S"))
        classes = classify_documents(root)
        counts = {"added": 0, "updated": 0, "removed": 0, "renamed": 0, "unchanged": 0, "errors": 0}
        manifest_paths = set()
        for item in manifest.files:
            rel, sha = item["path"], item["sha256"]
            manifest_paths.add(rel)
            row = self.conn.execute("SELECT sha256 FROM documents WHERE path=?", (rel,)).fetchone()
            if row and row["sha256"] == sha:
                counts["unchanged"] += 1
                continue
            try:
                self._index_file(root, rel, sha, classes.get(rel), status_map.get(rel), counts)
            except Exception as exc:  # registra e continua
                counts["errors"] += 1
                self.conn.execute(
                    "INSERT INTO errors(at,path,message) VALUES(?,?,?)",
                    (time.strftime("%Y-%m-%dT%H:%M:%S"), rel, f"{type(exc).__name__}: {exc}"),
                )
        for row in self.conn.execute("SELECT path, sha256 FROM documents").fetchall():
            if row["path"] in manifest_paths:
                continue
            new = self.conn.execute(
                "SELECT path FROM documents WHERE sha256=? AND path<>?",
                (row["sha256"], row["path"]),
            ).fetchone()
            if new:
                counts["renamed"] += 1
                self.conn.execute(
                    "INSERT INTO renames(at,old_path,new_path,sha256) VALUES(?,?,?,?)",
                    (time.strftime("%Y-%m-%dT%H:%M:%S"), row["path"], new["path"], row["sha256"]),
                )
            self._delete_path(row["path"])
            counts["removed"] += 1
        self.conn.commit()
        return counts

    def _index_file(self, root: Path, rel: str, sha: str, doc_class, status, counts: dict) -> None:
        assert self.conn is not None
        rel_norm = rel.replace("\\", "/")
        if _is_excluded(rel_norm):
            raise ValueError("caminho excluido pelo filtro do piloto")
        root_resolved = Path(root).resolve()
        target = (root_resolved / rel_norm).resolve()
        if os.path.commonpath([str(root_resolved), str(target)]) != str(root_resolved):
            raise ValueError("caminho fora da raiz autorizada")
        p = target
        raw = p.read_bytes()
        if len(raw) > MAX_FILE_BYTES:
            raise ValueError(f"arquivo acima do limite: {len(raw)}")
        if hashlib.sha256(raw).hexdigest() != sha:
            raise ValueError("hash do manifesto difere do arquivo")
        text = raw.decode("utf-8", errors="replace")
        sections = extract_sections(text, rel)
        title = Path(rel).stem
        missions = _mission_ids(rel, text)
        doc_date = _doc_date(rel, text)
        with self.conn:
            existed = self.conn.execute("SELECT 1 FROM documents WHERE path=?", (rel,)).fetchone()
            self._delete_path(rel, commit=False)
            for s in sections:
                self.conn.execute(
                    "INSERT INTO docs_fts(path,title,section,body,doc_class,doc_status,mission_ids) VALUES(?,?,?,?,?,?,?)",
                    (rel, title, s["heading"], s["body"], doc_class, status, missions),
                )
            self.conn.execute(
                "INSERT INTO documents(path,sha256,bytes,chars,sections,doc_class,doc_status,mission_ids,doc_date,indexed_at) VALUES(?,?,?,?,?,?,?,?,?,?)",
                (rel, sha, len(raw), len(text), len(sections), doc_class, status, missions, doc_date, time.strftime("%Y-%m-%dT%H:%M:%S")),
            )
        counts["updated" if existed else "added"] += 1

    def _delete_path(self, rel: str, commit: bool = True) -> None:
        assert self.conn is not None
        self.conn.execute("DELETE FROM docs_fts WHERE path=?", (rel,))
        self.conn.execute("DELETE FROM documents WHERE path=?", (rel,))
        if commit:
            self.conn.commit()

    # -- consulta ---------------------------------------------------------
    @staticmethod
    def safe_match(query: str, mode: str = "all") -> str:
        tokens = re.findall(r"[\wÀ-ÿ]+", query, flags=re.UNICODE)
        tokens = [t for t in tokens if len(t) > 1]
        if not tokens:
            raise ValueError("consulta vazia")
        quoted = [f'"{t}"' for t in tokens]
        op = " OR " if mode == "any" else " AND "
        return op.join(quoted)

    def query(self, text: str, limit: int = 10, mode: str = "all", doc_class: str | None = None) -> list[dict]:
        assert self.conn is not None
        match = self.safe_match(text, mode)
        sql = (
            "SELECT path,title,section,snippet(docs_fts,3,'[',']','…',20) AS snippet,"
            " length(body) AS body_bytes,"
            " doc_class, doc_status, mission_ids, bm25(docs_fts) AS score"
            " FROM docs_fts WHERE docs_fts MATCH ?"
        )
        params: list = [match]
        if doc_class:
            sql += " AND doc_class = ?"
            params.append(doc_class)
        sql += " ORDER BY score LIMIT ?"
        params.append(int(limit))
        return [dict(r) for r in self.conn.execute(sql, params).fetchall()]

    def stats(self) -> dict:
        assert self.conn is not None
        docs = self.conn.execute("SELECT COUNT(*) c, COALESCE(SUM(bytes),0) b, COALESCE(SUM(sections),0) s FROM documents").fetchone()
        return {
            "schema_version": self.schema_version(),
            "source_sha": self._meta("source_sha"),
            "corpus_id": self._meta("corpus_id"),
            "documents": docs["c"],
            "bytes": docs["b"],
            "sections": docs["s"],
            "fts_rows": self.conn.execute("SELECT COUNT(*) c FROM docs_fts").fetchone()["c"],
            "renames": self.conn.execute("SELECT COUNT(*) c FROM renames").fetchone()["c"],
            "errors": self.conn.execute("SELECT COUNT(*) c FROM errors").fetchone()["c"],
            "db_bytes": self.db_path.stat().st_size if self.db_path.exists() else 0,
        }


# --------------------------------------------------------------------------
# Funções de linha de comando
# --------------------------------------------------------------------------
def _load_manifest(path: Path) -> CorpusManifest:
    return CorpusManifest.from_dict(json.loads(Path(path).read_text(encoding="utf-8")))


def build_cmd(root: Path, db: Path, manifest_path: Path | None = None, source_sha: str = "") -> dict:
    manifest = _load_manifest(manifest_path) if manifest_path else build_manifest(Path(root), source_sha)
    with ContextIndex(db) as idx:
        counts = idx.build(Path(root), manifest)
        return {"counts": counts, "stats": idx.stats()}


def update_cmd(root: Path, db: Path, manifest_path: Path | None = None, source_sha: str = "") -> dict:
    return build_cmd(root, db, manifest_path, source_sha)


def query_cmd(db: Path, text: str, limit: int = 10, mode: str = "all", doc_class: str | None = None) -> list[dict]:
    with ContextIndex(db) as idx:
        return idx.query(text, limit=limit, mode=mode, doc_class=doc_class)


def stats_cmd(db: Path) -> dict:
    with ContextIndex(db) as idx:
        return idx.stats()
