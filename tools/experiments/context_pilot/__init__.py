"""Piloto experimental de recuperação de contexto (AUD-02.4B).

Código isolado do sistema de produção: indexa somente documentos Markdown
rastreados pelo Git em um banco SQLite FTS5 local e reconstruível.
Nenhuma dependência externa, nenhuma chamada de rede, nenhum servidor.
"""

from .indexer import (  # noqa: F401
    SCHEMA_VERSION,
    CorpusManifest,
    ContextIndex,
    build_cmd,
    build_manifest,
    classify_documents,
    extract_sections,
    query_cmd,
    stats_cmd,
    update_cmd,
)

__all__ = [
    "SCHEMA_VERSION",
    "CorpusManifest",
    "ContextIndex",
    "build_cmd",
    "build_manifest",
    "classify_documents",
    "extract_sections",
    "query_cmd",
    "stats_cmd",
    "update_cmd",
]