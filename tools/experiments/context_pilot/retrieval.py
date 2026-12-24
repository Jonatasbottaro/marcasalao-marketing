"""Recuperação documental progressiva e explicável (AUD-02.4C).

Módulo experimental aditivo sobre o esquema v1 do indexador SQLite FTS5:
- normalização de acentos, hífens, underscores e identificadores compostos;
- preservação de tokens alfanuméricos de um caractere (ex.: "1", "F", "G");
- BM25 com pesos por coluna (caminho, título, cabeçalho, corpo);
- cobertura de tokens no documento completo e dispersão entre seções, sem
  truncamento de candidatos por limite de linhas FTS;
- priorização moderada de documentos classificados como CANONICO no mapa
  documental, sem ocultar documentação histórica quando a consulta pede
  explicitamente histórico;
- recuperação progressiva (restritiva AND, estrutura caminho/título/seção,
  frase exata) com deduplicação por documento;
- saída estruturada com origem, classe, pontuação e indicação de truncamento.

Nenhum resultado de benchmark, lista de arquivos ou resposta específica é
embutida neste módulo. Funciona para consultas inéditas sobre o corpus.
"""

from __future__ import annotations

import math
import re
import sqlite3
import time
import unicodedata
from pathlib import Path

# Pesos BM25 das colunas indexadas: path, title, section, body.
BM25_WEIGHTS = (12.0, 8.0, 4.0, 1.0)

# Fator multiplicativo leve por classe documental (MAPA-DOCUMENTAL.md).
# Histórico continua recuperável, sobretudo em consultas sobre histórico.
CLASS_FACTORS = {
    "CANONICO": 1.35,
    "COMPLEMENTAR": 1.12,
    "REFERENCIA_TECNICA": 1.10,
    "PENDENTE_DE_REVISAO": 0.90,
    "HISTORICO": 0.90,
    "DESATUALIZADO": 0.75,
    "DUPLICADO": 0.70,
    "CONFLITANTE": 0.70,
}
DEFAULT_CLASS_FACTOR = 1.0

HISTORICAL_INTENT_RE = re.compile(
    r"\b(historic[oa]s?|antig[oa]s?|passad[oa]s?|arquivad[oa]s?|rodada|"
    r"relatorio\s+antigo|versao\s+anterior|20\d\d[-/.]\d\d)\b",
    re.IGNORECASE,
)
TOKEN_RE = re.compile(r"[0-9A-Za-zÀ-ÿ]+", re.UNICODE)
IDENTIFIER_RE = re.compile(r"(?:MS-[A-Z]+-\d+|AUD-\d{2}(?:\.\d+[A-Z]?)?|MKT-[A-Z]+-\d+|HF-FIRST-[\w.\-]+)")
MAX_TOKENS = 24
MIN_STAGE1_TOKENS = 2


def normalize(text: str) -> str:
    """Remove acentos e normaliza separadores para comparação determinística."""
    nfkd = unicodedata.normalize("NFKD", text or "")
    stripped = "".join(ch for ch in nfkd if not unicodedata.combining(ch))
    return re.sub(r"[-_/.]+", " ", stripped).casefold()


def tokenize(query: str) -> list[str]:
    """Extrai tokens FTS seguros, incluindo tokens alfanuméricos de 1 caractere."""
    seen: set[str] = set()
    tokens: list[str] = []
    for tok in TOKEN_RE.findall(normalize(query)):
        if tok not in seen:
            seen.add(tok)
            tokens.append(tok)
    return tokens[:MAX_TOKENS]


def quote_token(tok: str) -> str:
    """Cita token para impedir injeção de sintaxe FTS5."""
    return '"' + tok.replace('"', '""') + '"'


def safe_match(query: str, mode: str = "any") -> str:
    """Compatibilidade com a API do indexador; consulta sempre parametrizável."""
    tokens = tokenize(query)
    if not tokens:
        raise ValueError("consulta vazia")
    op = " OR " if mode == "any" else " AND "
    return op.join(quote_token(t) for t in tokens)


def _class_factor(doc_class: str | None, historical_intent: bool) -> float:
    factor = CLASS_FACTORS.get(doc_class or "", DEFAULT_CLASS_FACTOR)
    if historical_intent and doc_class in ("HISTORICO", "DESATUALIZADO"):
        return 1.0
    return factor


_NORM_CACHE: dict[tuple[str, int, float], dict[str, str]] = {}


def prepare(db_path: Path | str) -> dict:
    """Pré-computa texto normalizado por documento em tabela auxiliar do índice v2.

    Não altera `documents`, `docs_fts` nem o índice original do piloto.
    """
    db = Path(db_path).resolve()
    conn = sqlite3.connect(str(db), timeout=30)
    try:
        conn.execute(
            "CREATE TABLE IF NOT EXISTS doc_norm_cache("
            "path TEXT PRIMARY KEY, doc_norm TEXT NOT NULL, built_at TEXT NOT NULL)"
        )
        rows = conn.execute(
            "SELECT path, title, group_concat(section, ' ') AS sections,"
            " group_concat(body, ' ') AS bodies"
            " FROM docs_fts GROUP BY path"
        ).fetchall()
        now = time.strftime("%Y-%m-%dT%H:%M:%S")
        for path, title, sections, bodies in rows:
            norm = normalize(f"{path} {title or ''} {sections or ''} {bodies or ''}")
            conn.execute(
                "INSERT INTO doc_norm_cache(path,doc_norm,built_at) VALUES(?,?,?)"
                " ON CONFLICT(path) DO UPDATE SET doc_norm=excluded.doc_norm, built_at=excluded.built_at",
                (path, norm, now),
            )
        conn.commit()
        return {"documents": len(rows), "built_at": now}
    finally:
        conn.close()


def _load_doc_norms(conn: sqlite3.Connection, db: Path) -> dict[str, str]:
    stat = db.stat()
    key = (str(db), stat.st_size, stat.st_mtime)
    cached = _NORM_CACHE.get(key)
    if cached is not None:
        return cached
    try:
        rows = conn.execute("SELECT path, doc_norm FROM doc_norm_cache").fetchall()
        norms = {r[0]: r[1] for r in rows}
    except sqlite3.OperationalError:
        norms = {}
    _NORM_CACHE[key] = norms
    return norms


def _stage_match(tokens: list[str], stage: str) -> tuple[str, tuple]:
    quoted = [quote_token(t) for t in tokens]
    if stage == "and":
        return " AND ".join(quoted[:8]), ()
    if stage == "or":
        return " OR ".join(quoted), ()
    if stage == "structure":
        terms = " OR ".join(quoted)
        return f"(path : ({terms})) OR (title : ({terms})) OR (section : ({terms}))", ()
    if stage == "phrase":
        return '"' + " ".join(tokens[:6]).replace('"', '""') + '"', ()
    raise ValueError(f"estagio desconhecido: {stage}")


def query(
    db_path: Path | str,
    text: str,
    limit: int = 10,
    *,
    doc_class: str | None = None,
    historical_intent: bool | None = None,
    explain: bool = True,
) -> dict:
    """Recupera até `limit` documentos distintos, com pontuação explicável."""
    tokens = tokenize(text)
    if not tokens:
        raise ValueError("consulta vazia")
    if historical_intent is None:
        historical_intent = bool(HISTORICAL_INTENT_RE.search(normalize(text)))
    ident_tokens = [normalize(m) for m in IDENTIFIER_RE.findall(text or "")]
    core = [t for t in tokens if len(t) > 1 or t.isdigit()] or tokens
    phrase = normalize(" ".join(tokens[:6]))
    weights = ", ".join(str(w) for w in BM25_WEIGHTS)
    stages_run: list[str] = []

    db = Path(db_path).resolve()
    conn = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
    conn.row_factory = sqlite3.Row
    try:
        doc_norms = _load_doc_norms(conn, db)
        # Passo 1: todas as seções que casam com qualquer token (sem truncamento).
        or_match, _ = _stage_match(tokens, "or")
        rows = conn.execute(
            "SELECT f.path, f.title, f.section, f.body,"
            " snippet(docs_fts,3,'[',']','…',18) AS snippet,"
            " f.doc_class, f.doc_status, f.mission_ids,"
            " d.doc_date, d.sha256,"
            f" bm25(docs_fts,{weights}) AS bm25"
            " FROM docs_fts f"
            " LEFT JOIN documents d ON d.path = f.path"
            " WHERE docs_fts MATCH ?",
            (or_match,),
        ).fetchall()
        stages_run.append("or")

        groups: dict[str, dict] = {}
        for row in rows:
            path = row["path"]
            if doc_class and row["doc_class"] != doc_class:
                continue
            g = groups.get(path)
            if g is None:
                groups[path] = {
                    "path": path,
                    "title": row["title"],
                    "doc_class": row["doc_class"],
                    "doc_status": row["doc_status"],
                    "mission_ids": row["mission_ids"],
                    "doc_date": row["doc_date"],
                    "sha256": row["sha256"],
                    "parts": [row["section"] or ""],
                    "fallback_bodies": [row["body"] or ""],
                    "best_bm25": float(row["bm25"] or 0.0),
                    "best_snippet": row["snippet"],
                    "best_section": row["section"],
                    "hit_sections": 1,
                }
            else:
                g["parts"].append(row["section"] or "")
                g["fallback_bodies"].append(row["body"] or "")
                g["hit_sections"] += 1
                bm = float(row["bm25"] or 0.0)
                if bm < g["best_bm25"]:
                    g["best_bm25"] = bm
                    g["best_snippet"] = row["snippet"]
                    g["best_section"] = row["section"]

        # Passo 2: estágios progressivos restritivos (bônus de evidência).
        stage_bonus: dict[str, dict[str, float]] = {p: {} for p in groups}
        core_match, _ = _stage_match(core, "and") if len(core) >= MIN_STAGE1_TOKENS else (None, None)
        for stage, match in (
            ("and", core_match),
            ("structure", _stage_match(tokens, "structure")[0]),
            ("phrase", _stage_match(tokens, "phrase")[0] if len(tokens) >= 2 else None),
        ):
            if not match:
                continue
            try:
                hits = conn.execute("SELECT DISTINCT path FROM docs_fts WHERE docs_fts MATCH ?", (match,)).fetchall()
            except sqlite3.OperationalError:
                continue
            stages_run.append(stage)
            bonus = {"and": 2.0, "structure": 1.5, "phrase": 1.0}[stage]
            for h in hits:
                if h["path"] in stage_bonus:
                    stage_bonus[h["path"]][stage] = bonus

        ranked: list[dict] = []
        for path, g in groups.items():
            hay_path = normalize(path + " " + (g["title"] or "") + " " + " ".join(g["parts"]))
            hay_doc = doc_norms.get(path)
            if hay_doc is None:
                hay_doc = hay_path + " " + normalize(" ".join(g["fallback_bodies"]))
            coverage = sum(1 for t in core if t in hay_doc) / len(core)
            dispersion = math.log1p(g["hit_sections"])
            exact = 2.0 if all(t in hay_doc for t in core) else 0.0
            structural = 1.5 if all(t in hay_path for t in core[:4]) else 0.0
            identifier = 2.0 if ident_tokens and any(i and i in hay_path for i in ident_tokens) else 0.0
            phrase_hit = 1.0 if len(phrase) > 6 and phrase in hay_doc else 0.0
            factor = _class_factor(g["doc_class"], historical_intent)
            base = -g["best_bm25"]
            score = round(
                base * factor
                + (10.0 * coverage + exact + structural + identifier + phrase_hit) * factor
                + 1.0 * dispersion
                + sum(stage_bonus[path].values()),
                6,
            )
            ranked.append({
                "path": path,
                "score": score,
                "bm25": round(base, 6),
                "token_coverage": round(coverage, 3),
                "hit_sections": g["hit_sections"],
                "class_factor": factor,
                "stage_bonuses": stage_bonus[path],
                "doc_class": g["doc_class"],
                "doc_status": g["doc_status"],
                "mission_ids": g["mission_ids"],
                "doc_date": g["doc_date"],
                "sha256": g["sha256"],
                "title": g["title"],
                "section": g["best_section"],
                "snippet": g["best_snippet"],
                "source_reference": f"{path}:{g['best_section'] or 'documento'}",
            })
        ranked.sort(key=lambda r: (-r["score"], r["path"]))
        returned = ranked[:limit]
        result = {
            "query": text,
            "tokens": tokens,
            "historical_intent": historical_intent,
            "total_documents_found": len(ranked),
            "total_sections_matched": len(rows),
            "returned_documents": len(returned),
            "truncated": len(ranked) > limit,
            "stages": stages_run,
            "results": returned,
        }
        if explain:
            result["explanation"] = {
                "bm25_weights": list(BM25_WEIGHTS),
                "class_factors": CLASS_FACTORS,
                "deduplication": "melhor seção por documento; cobertura e dispersão no documento completo",
                "expansion": "aumentar limit ou consultar doc_class/termos adicionais",
                "partial": result["truncated"],
            }
        return result
    finally:
        conn.close()


def files(result: dict) -> list[str]:
    """Extrai caminhos ordenados para comparação pareada com o benchmark anterior."""
    return [r["path"] for r in result["results"]]


def output_chars(result: dict) -> int:
    """Volume de texto efetivamente entregue (snippet + metadados de origem)."""
    return sum(len(r["snippet"] or "") + len(r["source_reference"]) for r in result["results"])
