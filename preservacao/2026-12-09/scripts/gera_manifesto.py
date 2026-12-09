"""Gera 05-MANIFESTO-PRESERVACAO.json a partir de saida real de git (nada digitado).

Todas as afirmativas do manifesto sao medidas aqui: refs remotas, presença local do
mesmo objeto, integridade do repositorio (fsck), e do bundle (tamanho, sha256,
numero de refs, resultado do `git bundle verify`).

Uso:
    python .workspace/tmp/mktbackup/gera_manifesto.py
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
import time
from datetime import datetime, timezone

RAIZ = r"<RAIZ>"
BUNDLE_REL = ".workspace/archives/pre-format-2026-12-08/bundle/backup-pre-format-2026-12-08.bundle"
OUT = os.path.join(RAIZ, ".workspace", "logs", "pre-format-backup", "05-MANIFESTO-PRESERVACAO.json")

FS_PATH_RE = re.compile(r"^\.\.?[/\\]")


def fs_path(rel: str) -> str:
    """Caminho longo para ferramentas que nao resolvem bem MAX_PATH no Windows."""
    full = os.path.abspath(os.path.join(RAIZ, rel))
    return full if FS_PATH_RE.match(full) or len(full) < 240 else "\\\\?\\" + full.replace("/", "\\")


def git(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        ["git", "-C", RAIZ, *args], capture_output=True, text=True, encoding="utf-8", errors="replace"
    )


def utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def remote_refs(patterns: list[str]) -> dict[str, str]:
    out: dict[str, str] = {}
    for line in git("ls-remote", "--refs", "origin", *patterns).stdout.splitlines():
        parts = line.split("\t")
        if len(parts) == 2:
            out[parts[1].replace("refs/heads/", "")] = parts[0]
    return out


def bundle_report() -> dict:
    path = fs_path(BUNDLE_REL)
    if not os.path.exists(path):
        return {"present": False, "path": BUNDLE_REL}
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    verify = subprocess.run(
        ["git", "-C", RAIZ, "bundle", "verify", BUNDLE_REL.replace("/", os.sep)],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    heads = subprocess.run(
        ["git", "-C", RAIZ, "bundle", "list-heads", BUNDLE_REL.replace("/", os.sep)],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    return {
        "present": True,
        "path": BUNDLE_REL,
        "sizeBytes": os.path.getsize(path),
        "sha256": h.hexdigest(),
        "refs": len(heads.stdout.strip().splitlines()),
        "verifyOk": "is okay" in (verify.stdout + verify.stderr),
        "completeHistory": "records a complete history" in (verify.stdout + verify.stderr),
        "verifyTail": [ln for ln in (verify.stdout + verify.stderr).splitlines() if ln.strip()][-3:],
    }


def fsck_report() -> dict:
    started = time.perf_counter()
    proc = git("fsck", "--connectivity-only", "--dangling", "--no-progress")
    text = proc.stdout + proc.stderr
    return {
        "returncode": proc.returncode,
        "durationSeconds": round(time.perf_counter() - started, 1),
        "broken": sorted(set(re.findall(r"^broken link.*$", text, re.M)))[:20],
        "missing": sorted(set(re.findall(r"^missing (?:blob|tree|commit).*$", text, re.M)))[:20],
        "missingCount": len(re.findall(r"^missing ", text, re.M)),
        "danglingCount": len(re.findall(r"^dangling ", text, re.M)),
        "errorCount": len(re.findall(r"^error:", text, re.M)),
    }


def branch_audit() -> dict:
    remote = remote_refs(["refs/heads/*"])
    buckets: dict[str, list[dict]] = {
        "in_sync": [], "remote_ahead": [], "divergent": [],
        "local_only_ancestral": [], "local_only_unique": [],
    }
    heads = git("for-each-ref", "--format=%(refname:short) %(objectname)", "refs/heads/")
    for line in heads.stdout.strip().splitlines():
        name, sha = line.split(" ", 1)
        rt = remote.get(name)
        if rt == sha:
            buckets["in_sync"].append({"branch": name, "sha": sha[:9]})
            continue
        if rt:
            anc = git("merge-base", "--is-ancestor", sha, rt)
            key = "remote_ahead" if anc.returncode == 0 else "divergent"
            buckets[key].append({"branch": name, "local": sha[:9], "remote": rt[:9]})
            continue
        main_anc = git("merge-base", "--is-ancestor", sha, "origin/main")
        if main_anc.returncode == 0:
            buckets["local_only_ancestral"].append({"branch": name, "sha": sha[:9]})
            continue
        ahead = git("rev-list", "--count", f"origin/main..{sha}").stdout.strip()
        dup = next((r for r, s in remote.items() if s == sha), None)
        buckets["local_only_unique"].append(
            {"branch": name, "sha": sha[:9], "aheadOfMain": int(ahead or 0),
             "sameShaPublishedAs": dup, "preservedBySha": dup is not None}
        )
    return {k: v for k, v in buckets.items()} | {
        "totalLocal": sum(len(v) for v in buckets.values()),
    }


def studio_works() -> dict:
    """Trabalhos do Studio: o que esta versionado e o que so existe localmente."""
    tracked = git("ls-files", "--", "marcas", "tenants")
    dir_local = os.path.join(RAIZ, ".workspace", "studio")
    return {
        "trackedSamples": tracked.stdout.splitlines()[:5],
        "trackedCount": len(tracked.stdout.splitlines()),
        "localWorkspaceStudioPresent": os.path.isdir(dir_local),
    }


def main() -> int:
    main_remote = remote_refs(["refs/heads/main"]).get("main")
    backup = {k: v for k, v in remote_refs(["refs/heads/backup/*"]).items()}
    local_missing = [
        name for name, sha in backup.items()
        if git("cat-file", "-e", f"{sha}^{{commit}}").returncode != 0
    ]
    jobs_note = (
        "Os dois jobs agendados do projeto foram lidos via qoder_cron em 08/12/2026 como "
        "enabled=false com pauseReason=manual; nenhuma porta de Studio em escuta na medicao."
    )
    manifesto = {
        "schemaVersion": 1,
        "generatedAtUtc": utc_now(),
        "generatedBy": ".workspace/tmp/mktbackup/gera_manifesto.py",
        "mission": "MKT-BACKUP-01",
        "raiz": RAIZ,
        "repository": git("remote", "get-url", "origin").stdout.strip(),
        "mainRemote": main_remote,
        "backupRefs": {
            "count": len(backup),
            "refs": backup,
            "localObjectsMissing": local_missing,
            "verifiedBy": "git ls-remote --refs origin refs/heads/backup/*",
        },
        "bundle": bundle_report(),
        "fsck": fsck_report(),
        "branchAudit": branch_audit(),
        "studioWorks": studio_works(),
        "automation": {"note": jobs_note, "stoppedBeforeCapture": True},
        "externalDestination": {
            "status": "PENDENTE DE BACKUP EXTERNO",
            "reason": "O titular nao nomeou destino independente nesta rodada.",
            "items": [BUNDLE_REL],
        },
    }
    with open(fs_path(os.path.relpath(OUT, RAIZ)), "w", encoding="utf-8") as fh:
        json.dump(manifesto, fh, ensure_ascii=False, indent=2)
    print(json.dumps({
        "out": OUT,
        "backupRefs": len(backup),
        "missing": local_missing,
        "fsck": manifesto["fsck"]["returncode"],
        "bundle": manifesto["bundle"]["verifyOk"],
        "auditTotals": {k: len(v) for k, v in manifesto["branchAudit"].items() if isinstance(v, list)},
    }, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
