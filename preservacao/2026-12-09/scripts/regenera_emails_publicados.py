import json
import re
import subprocess

RAIZ = subprocess.run(["git", "rev-parse", "--show-toplevel"],
                      capture_output=True, text=True, check=True).stdout.strip()
SAIDA = RAIZ + "/.workspace/logs/pre-format-backup/20-EMAILS-PUBLICADOS.json"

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

PADRAO = re.compile(r"[A-Za-z0-9._%+-]+@(?:melhorsalao\.com\.br|gmail\.com|marcasalao\.local|github\.com)")


def mascara(e):
    local, dom = e.split("@")
    if len(local) <= 4:
        return local[:3] + "*" * max(1, len(local) - 3) + "@" + dom
    return local[:3] + "*" * (len(local) - 3) + "@" + dom


por_ref = {}
total_global = {}
refs_com_hit = []

for ref in REFS:
    saida = subprocess.run(
        ["git", "-C", RAIZ, "grep", "-I", "-n", "-E",
         "[A-Za-z0-9._%+-]+@(melhorsalao\\.com\\.br|gmail\\.com|marcasalao\\.local|github\\.com)", ref],
        capture_output=True, text=True, errors="replace",
    ).stdout
    por_end = {}
    for linha in saida.splitlines():
        partes = linha.split(":", 2)
        if len(partes) < 3:
            continue
        arquivo = partes[1]
        for m in PADRAO.findall(partes[2]):
            reg = por_end.setdefault(mascara(m), {"ocorrencias": 0, "arquivos": set()})
            reg["ocorrencias"] += 1
            reg["arquivos"].add(arquivo)
            total_global[mascara(m)] = total_global.get(mascara(m), 0) + 1
    if por_end:
        refs_com_hit.append(ref)
    por_ref[ref] = {
        k: {"ocorrencias": v["ocorrencias"], "arquivos": sorted(v["arquivos"])}
        for k, v in sorted(por_end.items())
    }

doc = {
    "metodo": "git grep -I -n por ref, sem deduplicacao de blob entre refs",
    "notaDeCorrecao": (
        "A versao anterior deste arquivo deduplicava blobs e atribuia cada arquivo a primeira ref "
        "que o continha, o que fez origin/main parecer sem ocorrencias. Esta versao mede cada ref "
        "isoladamente."
    ),
    "dominiosConsiderados": ["melhorsalao.com.br", "gmail.com", "marcasalao.local", "github.com"],
    "refsAuditadas": REFS,
    "refsComOcorrencia": refs_com_hit,
    "totalDeOcorrenciasPorEnderecoMascarado": dict(sorted(total_global.items(), key=lambda kv: -kv[1])),
    "porRef": por_ref,
}

with open(SAIDA, "w", encoding="utf-8") as fh:
    json.dump(doc, fh, ensure_ascii=False, indent=2)

print("refs com ocorrencia:", len(refs_com_hit), "de", len(REFS))
print("total por endereco:")
for k, v in doc["totalDeOcorrenciasPorEnderecoMascarado"].items():
    print("  %-40s %d" % (k, v))
print()
print("origin/main:")
for k, v in por_ref["origin/main"].items():
    print("  %-40s %d ocorrencia(s) em %d arquivo(s)" % (k, v["ocorrencias"], len(v["arquivos"])))
    for a in v["arquivos"]:
        print("       ", a)
