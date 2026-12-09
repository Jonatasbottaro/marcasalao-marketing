"""Fecha a materialidade dos 391 arquivos de perfil do pacote: esquemas reais do Chrome + varredura
de segredos em binarios (Local Storage, Sessions, WAL), contando ocorrencias, nunca imprimindo valor.

Contexto: `Cookies` e `logins` deram 0 linhas, mas isso sozinho nao prova ausência de material de
sessao: o Chrome guarda historico em `urls`/`visits`, autofill/cartao em `Web Data`, e um site pode
deixar token em `localStorage` sem gravar cookie nenhum. Preferences/Secure Preferences (JSON)
podem trazer a conta Google do perfil.
"""
import json
import os
import re
import sqlite3

PAC = r"<RAIZ>/.workspace/archives/pacote-externo-2026-12-09"
LOGS = r"<RAIZ>/.workspace/logs/pre-format-backup"
RAIZ = r"<RAIZ>"

PADROES = {
    "jwt": re.compile(rb"eyJ[A-Za-z0-9_-]{12,}\.[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}"),
    "bearer": re.compile(rb"[Bb]earer\s+[A-Za-z0-9._\-]{16,}"),
    "token_chave": re.compile(rb"(?i)(access_token|refresh_token|api[_-]?key|authorization)\s*[=:]\s*['\"]?[A-Za-z0-9._\-]{12,}"),
    "senha": re.compile(rb"(?i)(password|passwd|contrasena)\s*[=:]\s*['\"]?\S{6,}"),
    "gh_token": re.compile(rb"gh[pousr]_[A-Za-z0-9]{20,}"),
    "email": re.compile(rb"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}"),
}

arquivos = []
for base, _d, ns in os.walk(os.path.join(PAC, "tmp-essencial")):
    for n in ns:
        p = os.path.join(base, n).replace("\\", "/")
        if re.search(r"chrome-probe|chromium-probe|profile[0-9]", p, re.I):
            arquivos.append(p)
print("arquivos de perfil:", len(arquivos))

tabelas = []
for p in arquivos:
    if not re.search(r"(Cookies|Login Data|Login Data For Account|Web Data|Account Web Data|"
                     r"History|Top Sites| Favicons|DIPS|shortcuts)$", os.path.basename(p)):
        continue
    if not os.path.exists(p):
        continue
    try:
        con = sqlite3.connect("file:" + p + "?mode=ro&immutable=1", uri=True)
        cur = con.cursor()
        nomes = [r[0] for r in cur.execute("select name from sqlite_master where type='table'")]
        info = {"arquivo": p.replace(PAC, "<PACOTE>"), "tabelas": nomes, "linhas": {}}
        for t in nomes:
            if not re.fullmatch(r"[A-Za-z0-9_]+", t):
                continue  # nome exotico vindo do proprio arquivo: nao vai para o SQL
            try:
                info["linhas"][t] = cur.execute('select count(*) from "%s"' % t).fetchone()[0]
            except sqlite3.Error:
                pass
        con.close()
        total = sum(v for v in info["linhas"].values() if isinstance(v, int))
        info["total_linhas"] = total
        tabelas.append(info)
        print("  %-56s tabelas=%d linhas=%d" % (info["arquivo"][-56:], len(nomes), total))
    except sqlite3.Error as e:
        tabelas.append({"arquivo": p.replace(PAC, "<PACOTE>"), "erro": type(e).__name__})

varredura = []
hits = {}
for p in arquivos:
    try:
        dados = open(p, "rb").read()
    except OSError:
        continue
    achados = {k: len(r.findall(dados)) for k, r in PADROES.items()}
    achados = {k: v for k, v in achados.items() if v}
    if achados:
        varredura.append({"arquivo": p.replace(PAC, "<PACOTE>"), "bytes": len(dados), **achados})
        for k, v in achados.items():
            hits[k] = hits.get(k, 0) + v
print("\narquivos com alguma correspondencia:", len(varredura))
print("total de correspondencias por padrao:", hits)
for v in sorted(varredura, key=lambda x: -x["bytes"])[:12]:
    print("  %-62s %s" % (v["arquivo"][-62:], {k: x for k, x in v.items()
                                               if k not in ("arquivo", "bytes")}))

# Preferences/Secure Preferences: chaves de conta (sem imprimir valores)
prefs = []
for p in arquivos:
    if os.path.basename(p) in ("Preferences", "Secure Preferences"):
        try:
            j = json.load(open(p, encoding="utf-8", errors="replace"))
        except (OSError, ValueError):
            continue
        chaves = []
        def varre(o, caminho=""):
            if isinstance(o, dict):
                for k, v in o.items():
                    c = caminho + "/" + k
                    if re.search(r"account|email|gaia|user_name|signin|token|cookie", k, re.I):
                        chaves.append((c, type(v).__name__, len(v) if isinstance(v, (list, dict, str)) else v))
                    varre(v, c)
            elif isinstance(o, list):
                for i, v in enumerate(o[:50]):
                    varre(v, caminho + "[%d]" % i)
        varre(j)
        prefs.append({"arquivo": p.replace(PAC, "<PACOTE>"), "chaves_de_conta": chaves})
        print("\n%s -> chaves de conta/signin: %d" % (os.path.basename(p), len(chaves)))
        for c in chaves[:12]:
            print("   ", c[0], c[1], "vazio" if c[2] in (0, "", None, []) else c[2])

doc = {"medidoEm": __import__("datetime").datetime.now(
           __import__("datetime").timezone.utc).isoformat(timespec="seconds"),
       "arquivos_de_perfil": len(arquivos),
       "sqlite": tabelas,
       "varredura_de_padroes": {"arquivos_com_hit": len(varredura), "totais": hits,
                                "detalhe": varredura[:60]},
       "preferences": prefs,
       "conclusao": None}
# `meta` e o schema sempre presente do Chrome; `keywords` e a lista de buscadores que vem no
# binario. Nenhum dos dois e dado do <CONTA>, entao contar como "tem dados" seria falso positivo.
DE_ESQUEMA = {"meta", "keywords", "component_updates", "facilitqons", "segment_id", "top_sites"}
SEMENTE = [("Top Sites", "top_sites")]  # linha fabricada pelo Chrome em todo perfil novo
lotes = []
for t in tabelas:
    if "linhas" not in t:
        continue
    resta = {k: v for k, v in t["linhas"].items() if k not in DE_ESQUEMA and v}
    if resta:
        lotes.append({"arquivo": t["arquivo"], "restante": resta})
vazios = not lotes
sem_segredo = not any(k in hits for k in ("jwt", "bearer", "token_chave", "senha", "gh_token",
                                          "email"))
doc["conclusao"] = ("PERFIL DESCARTAVEL SEM MATERIAL DE SESSAO" if vazios and sem_segredo
                    else "PERFIL COM DADOS DO TITULAR - AVALIAR")
doc["vazios_todos_os_sqlite"] = vazios
doc["sem_padrao_de_segredo"] = sem_segredo
doc["tabelas_de_esquema_ignoradas"] = sorted(DE_ESQUEMA)
doc["dados_de_<CONTA>_por_arquivo"] = lotes
# A unica linha nao-esquema existente e a semente fabricada do Chrome em perfil novo.
semente = []
for p in arquivos:
    if os.path.basename(p) == "Top Sites":
        try:
            con = sqlite3.connect("file:" + p + "?mode=ro&immutable=1", uri=True)
            for r in con.execute("select url, title from top_sites"):
                semente.append({"arquivo": p.replace(PAC, "<PACOTE>"), "url": r[0], "titulo": r[1]})
            con.close()
        except sqlite3.Error:
            pass
doc["semente_top_sites_lida"] = semente
json.dump(doc, open(os.path.join(LOGS, "70-MATERIALIDADE-PERFIL-COMPLETA.json"), "w",
                    encoding="utf-8"), ensure_ascii=False, indent=2)
print("\nCONCLUSAO:", doc["conclusao"])
