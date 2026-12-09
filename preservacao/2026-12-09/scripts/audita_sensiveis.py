"""Auditoria de conteudo sensivel no branch de preservacao publicado.

Le o branch por plumbing (git ls-tree + cat-file --batch), sem checkout, e aplica padroes
de credencial, cabecalho de autenticacao, cookie, token, URL autenticada, chave privada e
dado pessoal. **Nunca imprime o valor encontrado** — apenas o nome do padrao, o caminho e
o numero da linha, para que o titular possa abrir o arquivo.

Uso:
    python .workspace/tmp/mktbackup/audita_sensiveis.py [branch]
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from collections import Counter, defaultdict

REPO = r"<RAIZ>"
OUT = os.path.join(REPO, ".workspace", "logs", "pre-format-backup", "06-RELATORIO-SEGURANCA.json")
BRANCH = sys.argv[1] if len(sys.argv) > 1 else "backup/pre-format-2026-12-08"

# (nome, regex, severidade)
PATTERNS = [
    ("token_github_classico", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{16,}\b"), "critica"),
    ("token_github_fino", re.compile(r"\bgithub_pat_[A-Za-z0-9_]{20,}\b"), "critica"),
    ("token_slack", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b"), "critica"),
    ("chave_aws", re.compile(r"\bAKIA[0-9A-Z]{16}\b"), "critica"),
    ("chave_privada", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"), "critica"),
    ("jwt", re.compile(r"\beyJ[A-Za-z0-9_\-]{12,}\.[A-Za-z0-9_\-]{12,}\.[A-Za-z0-9_\-]{8,}"), "critica"),
    ("openai_key", re.compile(r"\bsk-[A-Za-z0-9_\-]{20,}\b"), "critica"),
    ("authorization_header", re.compile(r"(?i)\bauthorization\s*[:=]\s*[\"']?(bearer|basic)\s+\S+"), "alta"),
    ("cookie_header", re.compile(r"(?i)\b(set-)?cookie\s*[:=]\s*\S{8,}"), "alta"),
    ("url_autenticada", re.compile(r"\b[a-z][a-z0-9+.\-]*://[^\s/:@]+:[^\s/@]+@[^\s/]+"), "alta"),
    ("atribuicao_segredo", re.compile(
        r"(?i)\b(api[_-]?key|apikey|secret|senha|password|passwd|access[_-]?token|refresh[_-]?token|"
        r"client[_-]?secret|private[_-]?key)\b\s*[:=]\s*[\"']?[A-Za-z0-9_\-./+=]{12,}"), "alta"),
    ("bearer_solto", re.compile(r"(?i)\bbearer\s+[A-Za-z0-9_\-.=]{20,}"), "alta"),
    ("email", re.compile(r"\b[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}\b"), "media"),
    ("telefone_br", re.compile(r"(?<!\d)(?:\+?55\s?)?\(?\d{2}\)?\s?9?\d{4}[-\s]?\d{4}(?!\d)"), "media"),
    ("cpf", re.compile(r"(?<!\d)\d{3}\.?\d{3}\.?\d{3}-?\d{2}(?!\d)"), "media"),
]

SKIP_SUFFIX = (".png", ".jpg", ".jpeg", ".gif", ".webp", ".mp4", ".zip", ".pdf", ".woff", ".woff2", ".ico")
MAX_BYTES = 4_000_000


def ls_files() -> list[tuple[str, str, int]]:
    out = subprocess.run(
        ["git", "-C", REPO, "ls-tree", "-r", "-l", BRANCH],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
    ).stdout
    files = []
    for line in out.splitlines():
        meta, path = line.split("\t", 1)
        parts = meta.split()
        if parts[1] != "blob":
            continue
        size = int(parts[3]) if parts[3].isdigit() else 0
        files.append((path, parts[2], size))
    return files


def read_blobs(entries: list[tuple[str, str, int]]) -> dict[str, str]:
    """Le os blobs em lote; devolve {caminho: texto} (binarios e grandes sao omitidos)."""
    wanted = [(p, sha) for p, sha, size in entries if size <= MAX_BYTES and not p.lower().endswith(SKIP_SUFFIX)]
    proc = subprocess.Popen(
        ["git", "-C", REPO, "cat-file", "--batch"],
        stdin=subprocess.PIPE, stdout=subprocess.PIPE,
    )
    payload = "".join(f"{sha}\n" for _, sha in wanted).encode()
    out, _ = proc.communicate(payload)
    result: dict[str, str] = {}
    pos = 0
    for path, _sha in wanted:
        nl = out.index(b"\n", pos)
        header = out[pos:nl].decode("ascii", "replace")
        pos = nl + 1
        if header.endswith("missing"):
            continue
        size = int(header.split()[-1])
        body = out[pos:pos + size]
        pos += size + 1
        if b"\x00" in body[:2048]:
            continue
        result[path] = body.decode("utf-8", "replace")
    return result


def main() -> int:
    entries = ls_files()
    blobs = read_blobs(entries)
    counts: Counter[str] = Counter()
    by_pattern: dict[str, list[dict]] = defaultdict(list)
    files_with_hits: set[str] = set()
    for path, text in blobs.items():
        for name, rx, sev in PATTERNS:
            for m in rx.finditer(text):
                counts[name] += 1
                files_with_hits.add(path)
                if len(by_pattern[name]) < 40:
                    line = text.count("\n", 0, m.start()) + 1
                    by_pattern[name].append({"path": path, "line": line, "severity": sev})
    emails = set()
    for path, text in blobs.items():
        for m in PATTERNS[12][1].finditer(text):
            emails.add(m.group().lower())
    domains = Counter(e.split("@")[-1] for e in emails)
    report = {
        "branch": BRANCH,
        "filesInTree": len(entries),
        "filesScanned": len(blobs),
        "filesSkippedBinaryOrLarge": len(entries) - len(blobs),
        "countsByPattern": dict(counts),
        "filesWithAnyHit": len(files_with_hits),
        "hitsByPattern": {k: v for k, v in by_pattern.items()},
        "emailDomains": dict(domains.most_common(15)),
        "uniqueEmails": len(emails),
        "note": "Nenhum valor sensivel e impresso: apenas padrao, caminho e linha.",
    }
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(report, fh, ensure_ascii=False, indent=2)
    print(json.dumps({
        "branch": BRANCH,
        "files": len(entries),
        "scanned": len(blobs),
        "counts": dict(counts),
        "filesWithHits": len(files_with_hits),
        "uniqueEmails": len(emails),
        "topDomains": domains.most_common(6),
    }, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
