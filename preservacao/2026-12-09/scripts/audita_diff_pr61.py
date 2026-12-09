import re
import subprocess

RAIZ = subprocess.run(["git", "rev-parse", "--show-toplevel"],
                      capture_output=True, text=True, check=True).stdout.strip()
BASE = "6568f5fea6ce06ee35d98abaf50d990f2cf5ce27"
HEAD = "eafbf7eb4e4f046dc77ccc5270d83e4a177e4dd0"

diff = subprocess.run(["git", "-C", RAIZ, "diff", BASE + ".." + HEAD],
                      capture_output=True, text=True, errors="replace").stdout

arquivos = subprocess.run(["git", "-C", RAIZ, "diff", "--name-status", BASE + ".." + HEAD],
                          capture_output=True, text=True).stdout
print("=== arquivos do diff ===")
print(arquivos)

PADROES = {
    "email": re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"),
    "caminho_estacao": re.compile(r"[A-Za-z]:[\\/]{1,2}Users[\\/]|[A-Za-z]:[\\/]Marketing|[A-Za-z]:[\\/]Repos"),
    "token_gh": re.compile(r"gh[pousr]_[A-Za-z0-9]{16,}"),
    "bearer": re.compile(r"[Bb]earer\s+[A-Za-z0-9._-]{8,}"),
    "authorization": re.compile(r"[Aa]uthorization\s*:"),
    "pem": re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    "cpf": re.compile(r"\b\d{3}\.\d{3}\.\d{3}-\d{2}\b"),
}

achados = {}
arquivo_atual = None
for linha in diff.splitlines():
    if linha.startswith("+++ b/"):
        arquivo_atual = linha[6:]
        continue
    if not linha.startswith("+") or linha.startswith("+++"):
        continue
    for nome, pad in PADROES.items():
        for m in pad.findall(linha):
            achados.setdefault(nome, []).append((arquivo_atual, linha[1:][:160]))

print("=== achados nas linhas ADICIONADAS ===")
if not achados:
    print("nenhum")
for nome, lista in achados.items():
    print("\n%s: %d ocorrencia(s)" % (nome, len(lista)))
    for arq, txt in lista[:12]:
        print("   %s | %s" % (arq, txt))
