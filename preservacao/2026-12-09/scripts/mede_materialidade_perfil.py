"""Decide a materialidade dos arquivos de perfil: perfis descartaveis de probe ou sessao viva?

Le em modo somente-leitura/imutavel e NAO imprime nenhum valor de cookie, senha ou token.
Reporta apenas: contagem de linhas, dominios distintos (dominio nao e credencial) e se ha
valores criptografados presentes. O objetivo e responder "isto da acesso a alguma conta?".
"""
import json
import os
import re
import sqlite3

PAC = r"<RAIZ>/.workspace/archives/pacote-externo-2026-12-09"
LOGS = r"<RAIZ>/.workspace/logs/pre-format-backup"
ALVOS = []
for base, _d, arquivos in os.walk(os.path.join(PAC, "tmp-essencial")):
    for n in arquivos:
        p = os.path.join(base, n).replace("\\", "/")
        if re.search(r"(^|/)(Cookies|Login Data|Login Data For Account|Web Data|"
                     r"Account Web Data|History|Top Sites)$", n):
            ALVOS.append(p)

relatorio = []
for p in sorted(ALVOS):
    url = "file:" + p.replace("/", "/") + "?mode=ro&immutable=1"
    item = {"arquivo": p.replace(PAC.replace("\\", "/"), "<PACOTE>"), "bytes": os.path.getsize(p)}
    try:
        con = sqlite3.connect(url, uri=True)
        cur = con.cursor()
        tabelas = [r[0] for r in cur.execute(
            "select name from sqlite_master where type='table'")]
        item["tabelas"] = tabelas
        if "cookies" in tabelas:
            n = cur.execute("select count(*) from cookies").fetchone()[0]
            enc = cur.execute(
                "select count(*) from cookies where length(encrypted_value) > 0").fetchone()[0]
            hosts = [r[0] for r in cur.execute(
                "select distinct host_key from cookies order by host_key limit 40")]
            item["cookies"] = {"linhas": n, "com_valor_criptografado": enc, "dominios": hosts}
        for t, col in (("logins", "origin_url"), ("autofill", "value_lower"),
                       ("history", "url"), ("top_sites", "url")):
            if t in tabelas and t != "cookies":
                try:
                    q = "select count(*) from %s" % t
                    item[t] = {"linhas": cur.execute(q).fetchone()[0]}
                    if t == "logins":
                        item[t]["origens"] = [r[0] for r in cur.execute(
                            "select distinct origin_url from logins order by origin_url limit 20")]
                    if t == "history":
                        item[t]["dominios"] = [r[0] for r in cur.execute(
                            "select distinct substr(url, 1, instr(substr(url,9),'/')+8) "
                            "from history order by 1 limit 30")]
                except sqlite3.Error:
                    pass
        con.close()
    except sqlite3.Error as e:
        item["erro"] = type(e).__name__
    relatorio.append(item)

doc = {"medidoEm": __import__("datetime").datetime.now(
           __import__("datetime").timezone.utc).isoformat(timespec="seconds"),
       "arquivos": len(relatorio), "detalhe": relatorio}
doms = set()
for it in relatorio:
    for k in ("cookies",):
        if k in it:
            doms.update(it[k]["dominios"])
doc["dominios_com_cookie"] = sorted(doms)
json.dump(doc, open(os.path.join(LOGS, "69-MATERIALIDADE-PERFIL.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=2)
print("arquivos inspecionados:", len(relatorio))
print("dominios com cookie:", sorted(doms))
for it in relatorio:
    c = it.get("cookies")
    if c:
        print("  %-58s linhas=%d cript=%d" % (it["arquivo"][-58:], c["linhas"],
                                              c["com_valor_criptografado"]))
    if "logins" in it:
        print("  %-58s logins=%d origens=%s" % (it["arquivo"][-58:], it["logins"]["linhas"],
                                                it["logins"].get("origens", [])[:4]))
    if "history" in it:
        print("  %-58s historico=%d" % (it["arquivo"][-58:], it["history"]["linhas"]))
