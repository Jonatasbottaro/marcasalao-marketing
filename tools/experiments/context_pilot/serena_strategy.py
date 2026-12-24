"""Estratégia experimental de consulta progressiva ao Serena (AUD-02.4C).

Endereça o volume excessivo observado em B04 (141.786 chars em uma única
chamada `search_for_pattern("snapshot")` sem filtro de caminho, 142 arquivos).
A estratégia não modifica o Serena nem ativa MCP: define planejamento,
seleção com orçamento explícito e relatório de truncamento verificável.
"""

from __future__ import annotations

import json
from pathlib import Path

STAGE1_MAX_CHARS = 8_000
STAGE2_MAX_CHARS = 24_000
STAGE3_MAX_CHARS = 64_000


def progressive_plan(question: str, profile: str = "M") -> list[dict]:
    """Plano de três etapas, da menor para a maior amplitudes de busca."""
    caps = {"S": 6_000, "M": STAGE2_MAX_CHARS, "L": STAGE3_MAX_CHARS, "XL": STAGE3_MAX_CHARS * 2}
    cap = caps.get(profile, STAGE2_MAX_CHARS)
    return [
        {
            "stage": 1,
            "goal": "identificar módulos e símbolos",
            "tools": ["find_symbol(include_body=false)", "list_dir / arquivos por diretório citado"],
            "path_scope": "diretórios explicitamente citados na pergunta",
            "max_chars": STAGE1_MAX_CHARS,
            "dedupe": "por símbolo e caminho",
        },
        {
            "stage": 2,
            "goal": "recuperar assinaturas, referências essenciais e trechos relevantes",
            "tools": ["find_symbol(include_body=false)", "find_referencing_symbols", "search_for_pattern(paths_include_glob=...)"],
            "path_scope": "diretórios identificados na etapa 1; excluir *-HISTORICO e testes não citados",
            "max_chars": cap,
            "dedupe": "por caminho + trecho",
        },
        {
            "stage": 3,
            "goal": "expandir somente quando a cobertura for insuficiente",
            "tools": ["search_for_pattern(com paginação e filtro)"],
            "path_scope": "novo diretório justificado por lacuna de cobertura",
            "max_chars": cap,
            "report": "total_encontrado, total_apresentado, critério, como_expandir, parcial",
        },
    ]


def select_progressive(files: list[str], max_chars: int, *, max_files: int = 12, avg_chars_per_file: int = 1_000) -> dict:
    """Seleção determinística com relatório explícito de truncamento.

    `avg_chars_per_file` é estimativa conservadora quando só se dispõe da lista
    de arquivos (sem corpo); com texto real, usar `select_texts`.
    """
    total = len(files)
    shown = files[:max_files]
    estimated_chars = min(len(shown) * avg_chars_per_file, max_chars)
    keep = max(1, min(max_files, max_chars // max(1, avg_chars_per_file)))
    shown = files[:keep]
    return {
        "totalFound": total,
        "totalShown": len(shown),
        "files": shown,
        "estimatedChars": min(len(shown) * avg_chars_per_file, max_chars),
        "criterion": "ordem de evidência do chamador, limitada por arquivos e orçamento de caracteres",
        "howToExpand": "solicitar próxima página ou restringir paths_include_glob e executar etapa 3",
        "partial": total > len(shown),
    }


def select_texts(items: list[dict], max_chars: int) -> dict:
    """Seleção por trecho com deduplicação e orçamento real de caracteres."""
    seen: set[str] = set()
    kept: list[dict] = []
    chars = 0
    for item in items:
        key = f"{item.get('path', '')}:{item.get('snippet', '')[:120]}"
        if key in seen:
            continue
        seen.add(key)
        text = item.get("text") or item.get("snippet") or ""
        cost = len(text) + len(item.get("path", ""))
        if kept and chars + cost > max_chars:
            break
        kept.append(item)
        chars += cost
    return {
        "totalFound": len(items),
        "totalShown": len(kept),
        "charsShown": chars,
        "maxChars": max_chars,
        "criterion": "ordem de pontuação do chamador, deduplicação por caminho+trecho, limite de caracteres",
        "howToExpand": "aumentar max_chars ou restringir o escopo de caminho e reconsultar",
        "partial": len(kept) < len(items),
    }


def analyze_historical_volume(results_c: Path, results_d: Path) -> dict:
    """Quantifica o domínio de B04 no volume histórico sem reexecutar Serena."""
    c = json.loads(results_c.read_text(encoding="utf-8"))
    d = json.loads(results_d.read_text(encoding="utf-8"))
    b04_c = c["queries"]["B04"]["calls"][0]
    b04_d = d["queries"]["B04"]
    total_d = sum(q["text_chars"] for q in d["queries"].values())
    files = b04_c["files"]
    progressive = select_progressive(files, STAGE2_MAX_CHARS, max_files=12)
    return {
        "b04_serena_chars": b04_c["text_chars"]["median"],
        "b04_serena_files": len(files),
        "b04_serena_time_s": b04_c["time_s"]["median"],
        "b04_combined_chars": b04_d["text_chars"],
        "combined_total_chars": total_d,
        "b04_share_of_combined": round(b04_d["text_chars"] / total_d, 4) if total_d else None,
        "progressive_stage2": progressive,
        "estimated_char_reduction_b04": b04_d["text_chars"] - progressive["estimatedChars"],
        "caveat": "estimativa sobre contagem de arquivos; não substitui medição de trechos reais",
    }
