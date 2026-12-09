"""Confere que os comandos ESCITOS no LEIA-ME funcionam como um restaurador os digitaria.

A integridade do pacote ja foi provada em Python (59-…json, 4.929/4.929). O que esta prova nao
cobre e a outra ponta: se as instrucoes de verificacao documentadas em LEIA-ME secao 3 e 4 estao
certas (indices de campo, modo de saida do sha256sum, casing do Get-FileHash, espacos em nomes).
Comando a comando, amostra limitada, somente leitura.
"""
import json
import os
import re
import subprocess
import time

RAIZ = r"<RAIZ>"
PAC = os.path.join(RAIZ, ".workspace", "archives", "pacote-externo-2026-12-09")
LOGS = os.path.join(RAIZ, ".workspace", "logs", "pre-format-backup")
MAN = os.path.join(PAC, "PACOTE.sha256")


def sh(cmd):
    p = subprocess.run(cmd, shell=True, cwd=PAC, capture_output=True)
    return p.returncode, p.stdout.decode(errors="replace"), p.stderr.decode(errors="replace")


inv = json.load(open(os.path.join(PAC, "inventario-pacote.json"), encoding="utf-8"))
esperado = inv["sha256DoManifesto"]

# 1) `sha256sum PACOTE.sha256`
rc, out, _ = sh("sha256sum PACOTE.sha256")
linha = out.strip()
observado = linha.split()[0]
c1 = {"comando": "sha256sum PACOTE.sha256", "saida": linha, "esperado": esperado,
      "bate": observado == esperado}

# 2) o pipeline documentado, INTEGRAL (sem amostra nem escape meu): `awk ... | sha256sum -c -`
linhas = open(MAN, encoding="utf-8").read().splitlines()
t0 = time.time()
rc, out, err = sh("""awk '{print $1"  "$2}' PACOTE.sha256 | sha256sum -c -""")
oks = len(re.findall(r": OK$", out, re.M))
fails = len(re.findall(r": FAILED", out)) + len(re.findall(r"FAILED open or read", out))
malformatados = len(re.findall(r"improperly formatted", err, re.I))
c2 = {"comando": """awk '{print $1"  "$2}' PACOTE.sha256 | sha256sum -c -""",
      "escopo": "manifesto integral", "ok": oks, "falhas": fails,
      "linhasMalFormatadas": malformatados, "rc": rc,
      "segundos": round(time.time() - t0, 1), "caudaStderr": err.strip()[-300:],
      "bate": oks == len(linhas) and fails == 0 and malformatados == 0}

# 3) nomes com espaco quebrariam o `$2` do awk
com_espaco = [l.split("  ")[1] for l in linhas if " " in l.split("  ")[1]]
c3 = {"caminhos_com_espaco": len(com_espaco), "exemplos": com_espaco[:5],
      "bate": not com_espaco}

# 4) o trecho PowerShell documentado, literal
ps = """
(Get-FileHash PACOTE.sha256 -Algorithm SHA256).Hash
Get-Content PACOTE.sha256 | Select-Object -First 5 | ForEach-Object {
  $p = $_ -split '  ', 3
  $ok = (Get-FileHash -Algorithm SHA256 $p[1]).Hash.ToLower() -eq $p[0]
  "{0}  {1}" -f $(if ($ok) {"OK"} else {"FALHOU"}), $p[1]
}
"""
p = subprocess.run(["powershell.exe", "-NoProfile", "-Command", ps], cwd=PAC, capture_output=True)
saida_ps = p.stdout.decode(errors="replace").strip().splitlines()
hash_ps = saida_ps[0].strip() if saida_ps else ""
ok_ps = sum(1 for l in saida_ps[1:] if l.startswith("OK "))
c4 = {"comando": "trecho PowerShell do LEIA-ME (Get-FileHash + -split '  ', 3)",
      "hashDoManifesto": hash_ps, "igualEsperadoCaseInsensitive": hash_ps.lower() == esperado,
      "arquivosOk": ok_ps, "amostra": 5,
      "bate": hash_ps.lower() == esperado and ok_ps == 5}

doc = {"pacote": PAC.replace(RAIZ, "<RAIZ>"),
       "entradasNoManifesto": len(linhas),
       "comandos": [c1, c2, c3, c4],
       "conclusao": "COMANDOS DO LEIA-ME OK" if all(c["bate"] for c in (c1, c2, c3, c4))
                    else "COMANDO DOCUMENTADO NAO BATE"}
import datetime
doc["medidoEm"] = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
dest = os.path.join(LOGS, "67-COMANDOS-DO-LEIA.json")
json.dump(doc, open(dest, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(json.dumps(doc, ensure_ascii=False, indent=2))
