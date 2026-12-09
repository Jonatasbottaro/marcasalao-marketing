import hashlib
import json
import os
import subprocess

RAIZ = subprocess.run(["git", "rev-parse", "--show-toplevel"],
                      capture_output=True, text=True, check=True).stdout.strip()
LOGS = os.path.join(RAIZ, ".workspace", "logs", "pre-format-backup")

REFS = [
    "origin/backup/hf004-dirty-2026-12-08",
    "origin/backup/i001-pr40-dirty-2026-12-08",
    "origin/backup/i006-rec41-2026-12-08",
    "origin/backup/i041-index-2026-12-08",
    "origin/backup/main-dirty-2026-12-08",
    "origin/backup/n003-dirty-2026-12-08",
    "origin/backup/n003-head-2026-12-08",
    "origin/backup/orphan-i008-2026-12-08",
    "origin/backup/orphan-i009-2026-12-08",
    "origin/backup/pre-format-2026-12-08",
    "origin/backup/qoder-continuity-2026-12-08",
    "origin/backup/r42-dirty-2026-12-08",
    "origin/backup/sim-i006-compat-2026-12-08",
    "origin/backup/studio-restante-2026-12-08",
    "origin/docs/restauracao-pos-formatacao-2026-12-08",
    "origin/feat/hf-first-01-studio-functional",
    "origin/feat/r42-presets-comerciais",
    "origin/main",
]

publicados = set()
for ref in REFS:
    p = subprocess.run(["git", "-C", RAIZ, "ls-tree", "-r", ref],
                       capture_output=True, text=True, errors="replace")
    for linha in p.stdout.splitlines():
        partes = linha.split(None, 3)
        if len(partes) >= 3 and partes[1] == "blob":
            publicados.add(partes[2])

CACHE_SEGMENTOS = {
    "npm-cache", "node-compile-cache", "python-cache", "cdp-profile", "chrome-profile",
    "chrome-profile-test", "puppeteer", "home", "temp", "cache", "ffmpeg-6.0.1",
    "ffmpeg-6.1", "ffmpeg-6.1-linux", "chromium-probe", "chrome-probe", "node_modules",
    ".venv", "venv", "dist", "build", "__pycache__", "pw-browsers", "gitbash", "pyvenv",
}

CACHE_EXTS = {".pak", ".pyc", ".hyb", ".woff2", ".model", ".pkl", ".binarypb", ".pma",
              ".db", ".old", ".lock", ".map"}


def blob_sha(dados):
    return hashlib.sha1(("blob %d\0" % len(dados)).encode() + dados).hexdigest()


doc = json.load(open(os.path.join(LOGS, "23-TMP-ESSENCIAL.json"), encoding="utf-8"))
rep = doc["reproduzivel"]

nao_publicados = []
publicados_local = 0
ausentes = 0
for x in rep:
    caminho = os.path.join(RAIZ, ".workspace", "tmp", x["rel"].replace("/", os.sep))
    if not os.path.isfile(caminho):
        ausentes += 1
        continue
    with open(caminho, "rb") as fh:
        dados = fh.read()
    if blob_sha(dados) in publicados or blob_sha(dados.replace(b"\r\n", b"\n")) in publicados:
        publicados_local += 1
        continue
    segmentos = set(x["rel"].split("/"))
    ext = os.path.splitext(x["rel"])[1].lower()
    em_cache = bool(segmentos & CACHE_SEGMENTOS) or ext in CACHE_EXTS
    nao_publicados.append({
        "rel": x["rel"],
        "bytes": x["bytes"],
        "ext": ext,
        "classificadoComoCache": em_cache,
    })

suspeitos = [x for x in nao_publicados if not x["classificadoComoCache"]]
suspeitos.sort(key=lambda x: -x["bytes"])

por_topo = {}
for x in suspeitos:
    topo = x["rel"].split("/")[0]
    por_topo.setdefault(topo, [0, 0])
    por_topo[topo][0] += 1
    por_topo[topo][1] += x["bytes"]

resumo = {
    "totalClassificadosReproduzivel": len(rep),
    "jaPublicadosEmAlgumaRef": publicados_local,
    "arquivosAusentesDoDisco": ausentes,
    "naoPublicados": len(nao_publicados),
    "naoPublicadosEmDiretorioDeCache": len(nao_publicados) - len(suspeitos),
    "naoPublicadosForaDeCache": len(suspeitos),
    "bytesNaoPublicadosForaDeCache": sum(x["bytes"] for x in suspeitos),
    "porDiretorioDeTopo": {k: {"arquivos": v[0], "bytes": v[1]} for k, v in
                           sorted(por_topo.items(), key=lambda kv: -kv[1][1])},
    "listaForaDeCache": suspeitos,
}

with open(os.path.join(LOGS, "26-AUDITORIA-REPRODUZIVEIS.json"), "w", encoding="utf-8") as fh:
    json.dump(resumo, fh, ensure_ascii=False, indent=2)

print("reproduzivel total:", len(rep))
print("ja publicados:", publicados_local)
print("ausentes do disco:", ausentes)
print("nao publicados:", len(nao_publicados))
print("nao publicados fora de cache:", len(suspeitos),
      "| bytes:", resumo["bytesNaoPublicadosForaDeCache"])
print()
for k, v in resumo["porDiretorioDeTopo"].items():
    print("  %-14s %5d arquivos %12d bytes" % (k, v["arquivos"], v["bytes"]))
print()
for x in suspeitos[:40]:
    print("  %12d  %s" % (x["bytes"], x["rel"]))
