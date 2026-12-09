"""Cria a Pull Request da branch documental via API REST oficial do GitHub.

O token vem da variavel de ambiente GH_TOKEN (preenchida por `git credential fill`) e
**nunca** e impresso. A saida mostra apenas campos publicos da PR criada.

Uso:
    GH_TOKEN=... python .workspace/tmp/mktbackup/cria_pr.py
"""

from __future__ import annotations

import json
import os
import urllib.error
import urllib.request

REPO = "Jonatasbottaro/marcasalao-marketing"
BODY_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pr-body-restauracao.md")
TITLE = "docs(backup): restauracao pos-formatacao, direcao HF-FIRST-01 e estado da BK-001"
HEAD = "docs/restauracao-pos-formatacao-2026-12-08"
BASE = "main"


def main() -> int:
    token = os.environ.get("GH_TOKEN", "")
    if not token:
        print("ERRO: GH_TOKEN vazio")
        return 2
    with open(BODY_PATH, encoding="utf-8") as fh:
        body = fh.read()
    payload = json.dumps(
        {"title": TITLE, "head": HEAD, "base": BASE, "body": body, "draft": False},
        ensure_ascii=False,
    ).encode("utf-8")
    req = urllib.request.Request(
        f"https://api.github.com/repos/{REPO}/pulls",
        data=payload,
        method="POST",
        headers={
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "Content-Type": "application/json",
            "User-Agent": "marcasalao-marketing-mkt-backup-01",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            data = json.load(resp)
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", "replace")
        try:
            detail = json.loads(detail).get("errors") or detail
        except ValueError:
            pass
        print(f"HTTP {exc.code}: {detail}")
        return 1
    print(json.dumps({
        "number": data.get("number"),
        "html_url": data.get("html_url"),
        "state": data.get("state"),
        "draft": data.get("draft"),
        "head": data.get("head", {}).get("sha"),
        "headRef": data.get("head", {}).get("ref"),
        "base": data.get("base", {}).get("sha"),
        "baseRef": data.get("base", {}).get("ref"),
        "mergeable": data.get("mergeable"),
        "mergeable_state": data.get("mergeable_state"),
        "changed_files": data.get("changed_files"),
        "additions": data.get("additions"),
        "deletions": data.get("deletions"),
        "commits": data.get("commits"),
    }, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
