"""Audita o achado: perfis de navegador dentro do pacote externo (exposicao possivel de sessao).

Descobre, sem imprimir nenhum valor de conteudo:
  (a) quais arquivos do pacote sao material de perfil de navegador e o tamanho de cada grupo;
  (b) se algum deles foi PUBLICADO em alguma ref remota viva (main, branches de preservacao,
      studio) - isso decide se e so um defeito local do pacote ou uma exposicao no GitHub;
  (c) se o scanner de segredos da missao cobriu esses arquivos (sao SQLite/binarios, logo o
      varredura "como texto" nao os leu - a alegacao "sem token vivo" nao os alcanca);
  (d) presenca de marcadores de sessao/credencial por nome de arquivo, e se os blobs binarios
      contem strings legiveis de URL/cookie (contagem, nunca o texto).

Somente leitura. Nada e copiado, movido ou apagado aqui.
"""
import json
import os
import re
import subprocess

RAIZ = r"<RAIZ>"
PAC = os.path.join(RAIZ, ".workspace", "archives", "pacote-externo-2026-12-09")
LOGS = os.path.join(RAIZ, ".workspace", "logs", "pre-format-backup")
MAN = os.path.join(PAC, "PACOTE.sha256")
PERFIL = re.compile(r"chrome-probe|chromium-probe|profile[0-9]|/Default/|Sessions_Encrypted|"
                    r"Local Storage|Network/Cookies|Login Data|Web Data|Top Sites|"
                    r"Device Bound Sessions|Bookmarks|Preferences|History", re.I)
CRITICO = re.compile(r"(^|/)(Cookies|Login Data.*|Web Data|Account Web Data|History|"
                     r"Preferences|Secure Preferences|SessionStorage|Sessions_Encrypted|"
                     r"Device Bound Sessions|Top Sites|Login Data For Account)$", re.I)


def g(*a):
    r = subprocess.run(["git", "--no-optional-locks", "-C", RAIZ] + list(a), capture_output=True)
    return r.returncode, r.stdout.decode(errors="replace"), r.stderr.decode(errors="replace")


linhas = open(MAN, encoding="utf-8").read().splitlines()
entradas = []
for l in linhas:
    partes = l.split("  ")
    if len(partes) >= 2:
        entradas.append((partes[0], "  ".join(partes[1:-1]) if len(partes) > 2 else partes[1],
                         int(partes[-1]) if partes[-1].isdigit() else 0))

perfis = [(h, c, t) for h, c, t in entradas if PERFIL.search(c)]
criticos = [(h, c, t) for h, c, t in perfis if CRITICO.search(c)]
print("entradas no manifesto:", len(entradas))
print("arquivos de perfil de navegador:", len(perfis), "| bytes:", sum(t for _h, _c, t in perfis))
print("  dos quais critico (cookies/sessao/historico/preferences):", len(criticos),
      "| bytes:", sum(t for _h, _c, t in criticos))

# (b) publicado em ref remota viva?
rc, out, _ = g("ls-remote", "--heads", "origin")
vivas = {}
for l in out.splitlines():
    if l.strip():
        s, ref = l.split("\t")
        vivas[ref] = s
ALVO = ["refs/heads/main", "refs/heads/docs/consolidacao-final-2026-12-09",
        "refs/heads/backup/mkt-backup-01b-2026-12-09", "refs/heads/backup/studio-restante-2026-12-08"]
publicado = {}
for ref in ALVO:
    sha = vivas.get(ref)
    if not sha:
        publicado[ref] = "ref ausente"
        continue
    if g("cat-file", "-e", sha + "^{commit}")[0] != 0:
        rc2, _o2, _e2 = g("fetch", "origin", "+%s:refs/qoder-audit/%s" % (sha, ref.split("/")[-1]))
        if g("cat-file", "-e", sha + "^{commit}")[0] != 0:
            publicado[ref] = "objetos indisponiveis na estacao (fetch rc %s)" % rc2
            continue
    rc3, arvore, _ = g("ls-tree", "-r", "--name-only", sha)
    hits = [p for p in arvore.splitlines() if PERFIL.search(p)]
    hitcrit = [p for p in hits if CRITICO.search(p)]
    publicado[ref] = {"arquivos_na_ref": len(arvore.splitlines()), "perfis": len(hits),
                      "criticos": len(hitcrit), "exemplos": hitcrit[:3]}
    print("%-58s perfis=%d criticos=%d" % (ref, len(hits), len(hitcrit)))

# (c) o scanner de texto cobriu?
cobertos, nao_cobertos = 0, []
for _h, c, t in criticos:
    p = os.path.join(PAC, c.replace("/", os.sep))
    try:
        with open(p, "rb") as fh:
            bloco = fh.read(4096)
        if b"\x00" in bloco:
            nao_cobertos.append(c)
        else:
            cobertos += 1
    except OSError:
        nao_cobertos.append(c + " (nao lido)")
print("criticos lidos como texto pelo scanner:", cobertos, "| binarios (FORA da varredura):",
      len(nao_cobertos))

# (d) URLs/strings legiveis dentro dos binarios criticos (contagem apenas)
com_url = []
for _h, c, t in criticos:
    if c in nao_cobertos or (c + " (nao lido)") in nao_cobertos:
        p = os.path.join(PAC, c.replace("/", os.sep))
        try:
            dados = open(p, "rb").read()
        except OSError:
            continue
        if re.search(rb"https?://", dados):
            com_url.append({"arquivo": c, "bytes": t,
                            "ocorreencias_url": len(re.findall(rb"https?://", dados))})
print("binarios criticos com strings de URL:", len(com_url))

doc = {"geradoEm": __import__("datetime").datetime.now(
           __import__("datetime").timezone.utc).isoformat(timespec="seconds"),
       "entradasNoManifesto": len(entradas),
       "perfil_arquivos": len(perfis), "perfil_bytes": sum(t for _h, _c, t in perfis),
       "critico_arquivos": len(criticos), "critico_bytes": sum(t for _h, _c, t in criticos),
       "criticos_por_grupo": {},
       "publicado_em_ref_viva": publicado,
       "scanner_de_texto_cobriu": cobertos,
       "binarios_fora_da_varredura": len(nao_cobertos),
       "binarios_com_strings_url": len(com_url),
       "exemplos_url_em_binario": [x["arquivo"] for x in com_url[:8]]}
for _h, c, t in criticos:
    chave = "hf007/chrome-probe" if "chrome-probe/" in c and "chromium" not in c else (
        "hf007/chromium-probe" if "chromium-probe" in c else "outro")
    d = doc["criticos_por_grupo"].setdefault(chave, {"arquivos": 0, "bytes": 0})
    d["arquivos"] += 1
    d["bytes"] += t
json.dump(doc, open(os.path.join(LOGS, "68-EXPOSICAO-PERFIL-NAVEGADOR.json"), "w",
                    encoding="utf-8"), ensure_ascii=False, indent=2)
print("\ngravado: 68-EXPOSICAO-PERFIL-NAVEGADOR.json")
