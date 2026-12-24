"""Perfis experimentais de orçamento de recuperação (AUD-02.4C).

Os limites são derivados das medições locais de AUD-02.4B e AUD-02.4C
(caracteres e tokens cl100k_base), não de valores arbitrários nem de
configuração de IDE ou modelo. Nunca reduzem requisitos obrigatórios:
contexto obrigatório (TIPO A) é sempre recuperado integralmente e sinalizado
quando ausente.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Profile:
    name: str
    examples: str
    max_documents: int
    max_code_files: int
    max_sections: int
    max_chars: int
    max_tokens_estimated: int
    serena: str
    fts5: str
    grep: str
    expansion: str


# Valores de projeto derivados do benchmark pareado (20 consultas):
# mediana B_after ~ 10 documentos, ~1.950 chars, ~690 tokens cl100k_base;
# B04/Serena sem limite = 141.786 chars em uma única chamada.
PROFILES: dict[str, Profile] = {
    "S": Profile(
        "S",
        "atualização documental, correção textual, localização de arquivo, consulta de missão",
        max_documents=6,
        max_code_files=3,
        max_sections=12,
        max_chars=12_000,
        max_tokens_estimated=4_500,
        serena="desnecessário",
        fts5="obrigatório sob demanda + continuidade TIPO A",
        grep="complementar (nome de arquivo/identificador)",
        expansion="aumentar limit para M ou consultar doc_class",
    ),
    "M": Profile(
        "M",
        "correção de interface, correção de teste, implementação localizada, diagnóstico de CI",
        max_documents=10,
        max_code_files=8,
        max_sections=24,
        max_chars=32_000,
        max_tokens_estimated=11_000,
        serena="opcional por projeto (find_symbol/referências, modo leitura)",
        fts5="sob demanda, com 10 documentos distintos",
        grep="obrigatório para código e YAML/JSON",
        expansion="segunda etapa de símbolos ou escopo por diretório",
    ),
    "L": Profile(
        "L",
        "auditoria de arquitetura, refatoração modular, correção transversal, dependências",
        max_documents=20,
        max_code_files=20,
        max_sections=48,
        max_chars=80_000,
        max_tokens_estimated=26_000,
        serena="recomendado em modo leitura com consulta progressiva",
        fts5="sob demanda, calibração + avaliação",
        grep="obrigatório para variedades de arquivo",
        expansion="terceira etapa por diretório/símbolo com relatório parcial",
    ),
    "XL": Profile(
        "XL",
        "auditoria integral, reconciliação de branches, investigação audiovisual",
        max_documents=40,
        max_code_files=40,
        max_sections=96,
        max_chars=160_000,
        max_tokens_estimated=52_000,
        serena="opcional por etapa, nunca em busca genérica sem filtro",
        fts5="índice reconstruído para o SHA sob análise",
        grep="obrigatório, com recortes por fase",
        expansion="dividir em sub-tarefas por camada, não elevar limite único",
    ),
}


def get(name: str) -> Profile:
    if name not in PROFILES:
        raise ValueError(f"perfil desconhecido: {name}")
    return PROFILES[name]


def budget_report(result: dict, profile: Profile) -> dict:
    """Resume consumo real de um resultado de recuperação frente ao perfil."""
    rows = result.get("results", [])
    text = "".join((r.get("snippet") or "") + (r.get("source_reference") or "") for r in rows)
    chars = len(text)
    distinct_docs = len({r.get("path") for r in rows})
    return {
        "profile": profile.name,
        "documents": distinct_docs,
        "sections": len(rows),
        "chars": chars,
        "bytes": len(text.encode("utf-8")),
        "tokens": "NAO_MEDIDOS",
        "within_document_limit": distinct_docs <= profile.max_documents,
        "within_char_limit": chars <= profile.max_chars,
        "truncated_by_retriever": bool(result.get("truncated")),
        "expansion_hint": profile.expansion,
    }
