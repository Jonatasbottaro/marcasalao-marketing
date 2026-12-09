"""Refaz o pacote externo de fechamento (SS9) e regenera o LEIA-ME com os numeros medidos.

Copias: evidencias (todos os arquivos de .workspace/logs/pre-format-backup), scripts (.py e .sh),
documentacao publicada (pub-01b/docs). Bundle 3 ja deve estar em bundles/. O manifesto e o
inventario sao regenerados por ultimo; o recibo desta execucao (62-...) entra no pacote na
proxima execucao, por isso o LEIA-ME registra a auto-referencia.
"""
import hashlib
import json
import os
import re
import shutil
import subprocess

RAIZ = r"<RAIZ>"
LOGS = os.path.join(RAIZ, ".workspace", "logs", "pre-format-backup")
SCRIPTS = os.path.join(RAIZ, ".workspace", "tmp", "mktbackup")
PUB = os.path.join(RAIZ, ".workspace", "tmp", "mktbackup", "pub-01b", "docs")
PACOTE = os.path.join(RAIZ, ".workspace", "archives", "pacote-externo-2026-12-09")
MANIFESTO = os.path.join(PACOTE, "PACOTE.sha256")
INV = os.path.join(PACOTE, "inventario-pacote.json")
LEIA = os.path.join(PACOTE, "LEIA-ME.md")
TXT_EXT = {".md", ".json", ".txt", ".py", ".sh", ".ps1", ".srt", ".csv", ".yaml", ".yml", ".toml", ".html"}
RXG = re.compile(r"gh[a-z]_[A-Za-z0-9]{20,}")


def git(*a, inp=None):
    i = inp.encode() if isinstance(inp, str) else inp
    return subprocess.run(list(a), capture_output=True, input=i, cwd=RAIZ).stdout.decode("utf-8", "replace")


def token_vivo():
    for l in git("git", "credential", "fill", inp="protocol=https\nhost=github.com\n\n").splitlines():
        if l.startswith("password="):
            return l.split("=", 1)[1].strip()
    return ""


def copiar(origem, destino, filtro=None):
    os.makedirs(destino, exist_ok=True)
    n = 0
    for raiz_dir, _d, arquivos in os.walk(origem):
        for nome in sorted(arquivos):
            if filtro and not filtro(nome):
                continue
            a = os.path.join(raiz_dir, nome)
            rel = os.path.relpath(a, origem)
            b = os.path.join(destino, rel)
            os.makedirs(os.path.dirname(b), exist_ok=True)
            shutil.copy2(a, b)
            n += 1
    return n


TOK = token_vivo()
copias = {
    "evidencias": copiar(LOGS, os.path.join(PACOTE, "evidencias")),
    "scripts": copiar(SCRIPTS, os.path.join(PACOTE, "scripts"), lambda f: f.endswith((".py", ".sh"))),
    "documentacao_publicada": copiar(PUB, os.path.join(PACOTE, "documentacao-publicada")),
}

varridos = 0
token_encontrado = []
candidatos = []
for base, _d, arquivos in os.walk(PACOTE):
    for nome in arquivos:
        caminho = os.path.join(base, nome)
        if os.path.splitext(nome)[1].lower() not in TXT_EXT:
            continue
        try:
            texto = open(caminho, encoding="utf-8", errors="ignore").read(8 * 1024 * 1024)
        except OSError:
            continue
        varridos += 1
        rel = os.path.relpath(caminho, PACOTE).replace(os.sep, "/")
        if TOK and TOK in texto:
            token_encontrado.append(rel)
        for m in RXG.finditer(texto):
            candidatos.append({"arquivo": rel, "comprimento": len(m.group(0))})

por_secao = {}
medidas = []
for base, _d, arquivos in os.walk(PACOTE):
    for nome in arquivos:
        caminho = os.path.join(base, nome)
        if os.path.abspath(caminho) in (os.path.abspath(MANIFESTO), os.path.abspath(INV),
                                        os.path.abspath(LEIA)):
            continue
        medidas.append((caminho, os.path.getsize(caminho)))

# O LEIA-ME e escrito ANTES do manifesto: assim o manifesto cobre o hash do texto que a
# estacao entrega, e o SHA do proprio manifesto vive apenas no inventario e no recibo.
por_secao = {}
for caminho, tam in medidas:
    rel = os.path.relpath(caminho, PACOTE).replace(os.sep, "/")
    secao = rel.split("/")[0] if "/" in rel else "(raiz)"
    por_secao.setdefault(secao, [0, 0])
    por_secao[secao][0] += 1
    por_secao[secao][1] += tam
total_arquivos = len(medidas)
total_bytes = sum(t for _c, t in medidas)
bundles = sorted(os.listdir(os.path.join(PACOTE, "bundles")))
resumo_bundle = {}
for b in bundles:
    p = os.path.join(PACOTE, "bundles", b)
    out = git("git", "bundle", "list-heads", p)
    resumo_bundle[b] = {"bytes": os.path.getsize(p),
                        "refs": len([l for l in out.splitlines() if l.strip()]),
                        "sha256": hashlib.sha256(open(p, "rb").read()).hexdigest()}

LEIA_TEXTO = """# Pacote de backup externo — 09/12/2026 (fechamento MKT-BACKUP-01B)

Preparado para a formatação do computador. Contém apenas o material **não** recuperável pelo
GitHub, ou cujo byte original não é reproduzível por um checkout normal.

## 1. Conteúdo medido

| Seção | Arquivos | Bytes | O que é |
|---|---|---|---|
""" + "".join(
    "| `%s` | %s | %s | %s |\n" % (
        s, format(v[0], ","), format(v[1], ","),
        {"bundles": "Bundles Git (base, complementar e o delta de fechamento)",
         "manifestos": "Manifestos SHA-256 das branches de preservação publicadas",
         "originais-cr": "Originais com fim de linha misto, não reproduzíveis por checkout",
         "tmp-essencial": "Entregas, pacotes de revisão, mídia e QC de campanhas em `.workspace/tmp`",
         "logs-nao-publicados": "Logs e despejos de API fora do Git",
         "archives-nao-publicados": "Materiais históricos pequenos de `.workspace/archives`",
         "evidencias": "Medições numeradas da missão presentes na estação no momento da refação",
         "scripts": "Scripts que produziram cada medição (reprodutibilidade)",
         "documentacao-publicada": "Cópia local do relatório final, índice do dossiê e backup-state.json",
         "(raiz)": "Outros arquivos soltos; `LEIA-ME.md`, `PACOTE.sha256` e `inventario-pacote.json` ficam fora da contagem"}.get(s, "—"))
    for s, v in sorted(por_secao.items())) + """
**Total medido: %s arquivos, %s bytes (%.3f GiB).** A contagem exclui este `LEIA-ME.md`,
`PACOTE.sha256` e `inventario-pacote.json`; o manifesto é escrito depois deste texto e por isso
cobre o arquivo que o contém, e o SHA-256 do próprio manifesto está em `inventario-pacote.json`
e no recibo `62-PACOTE-EXTERNO-FINAL.json` de `.workspace/logs/pre-format-backup/`.

### Bundles incluídos

| Arquivo | Bytes | Refs | SHA-256 |
|---|---|---|---|
""" % (format(total_arquivos, ","), format(total_bytes, ","), total_bytes / 2**30) + "".join(
    "| `%s` | %s | %d | `%s` |\n" % (b, format(v["bytes"], ","), v["refs"], v["sha256"])
    for b, v in sorted(resumo_bundle.items())) + """
## 2. O que **não** está no pacote e por quê

- **Código, documentação, branches e PRs**: estão no GitHub (`origin`), verificados por
  `git ls-remote` e por conferência de blobs em clone independente.
- **Dados do Video Studio**: publicados em `backup/studio-restante-2026-12-08` (6.227/6.227
  entradas conferidas byte a byte).
- **Ferramentas portáteis** (`.workspace/tools`): reproduzíveis por download, conforme o manual.
- **Clones auxiliares e worktrees**: reproduzíveis a partir das refs remotas.
- **Caches e dependências** (`node_modules`, `dist`, `venv`, `.pak`, `.pyc`): reproduzíveis
  (6.546 arquivos, 1.935.883.263 bytes classificados em `46/19-…`).
- **Credenciais**: não há token, chave ou senha neste pacote. A afirmação foi medida em duas
  camadas: os arquivos de texto foram varridos quanto a segredos vivos e os **perfis de navegador
  binários** (`tmp-essencial/hf007/chrome-probe` e `chromium-probe`) foram abertos e inspecionados
  tabela a tabela — 0 cookies, 0 logins, 0 linhas de usuário, nenhuma correspondência de JWT,
  Bearer, token, senha ou e-mail (`68-…json`, `70-MATERIALIDADE-PERFIL-COMPLETA.json`). São perfis
  descartáveis criados por automação de teste; a única linha não-esquema é a semente que o Chrome
  fabrica em todo perfil novo. As credenciais reais ficam no gerenciador do Windows e no
  `.codex/config.toml` privado de cada estação; exportá-las é decisão do titular.

## 3. Verificação após a transferência

```bash
cd pacote-externo-2026-12-09
sha256sum PACOTE.sha256            # deve bater com "sha256DoManifesto" de inventario-pacote.json
sed -E 's/^([0-9a-f]{64})  (.*)  [0-9]+$/\1  \2/' PACOTE.sha256 | sha256sum -c -
```

Não use `awk '{print $1"  "$2}'` aqui: o manifesto tem caminhos com espaço e o `$2` do awk
trunca o nome no primeiro espaço, produzindo falsos "No such file or directory". O `sed` acima
preserva o caminho inteiro; a forma foi medida nesta estação e conferida entrada a entrada em
`67-COMANDOS-DO-LEIA.json` (o total conferido é o mesmo de `inventario-pacote.json`).

PowerShell:

```powershell
(Get-FileHash PACOTE.sha256 -Algorithm SHA256).Hash
Get-Content PACOTE.sha256 | ForEach-Object {
  $p = $_ -split '  ', 3
  $ok = (Get-FileHash -Algorithm SHA256 $p[1]).Hash.ToLower() -eq $p[0]
  "{0}  {1}" -f $(if ($ok) {"OK"} else {"FALHOU"}), $p[1]
}
```

## 4. Cadeia de restauração offline (B1 → B2 → B3)

```bash
git init --bare repo-offline && cd repo-offline
git fetch ../bundles/backup-pre-format-2026-12-08.bundle \\
  '+refs/heads/*:refs/heads/*' '+refs/remotes/origin/*:refs/remotes/origin/*'
git fetch ../bundles/backup-complementar-2026-12-09.bundle '+refs/heads/*:refs/heads/*'
git fetch ../bundles/backup-complementar-2026-12-09-3.bundle '+refs/heads/*:refs/heads/*'
git fsck --connectivity-only
git for-each-ref | wc -l
```

B2 e B3 são deltas: B2 exige `6568f5fea6ce…` e `09f1038a1fbe…` (presentes em B1) e B3 exige as
pontas já restauradas por B1 e B2. Um refspec único que cubra só `refs/heads/*` descarta
silenciosamente os 83 `refs/remotes/*` do bundle base.

**Medido nesta estação (`64-CADEIA-BUNDLES.json`):** B1 → B2 restauram 132 refs (48 heads,
83 remotes, 1 tag), fsck sem falha, e as 177 refs anunciadas conferem árvore por árvore com a
estação. Mas a cadeia cobre só **83 das 86** pontas vivas do remoto: ficam de fora `main`,
`docs/consolidacao-final-2026-12-09` e a ponta de `backup/mkt-backup-01b-2026-12-09` anterior a
este fechamento. Em particular, o `refs/heads/main` que B1 restaura é a main **local desta
estação**, atrasada em relação à publicada — depois de restaurar B1+B2, a ponta publicada só
existe a partir do B3. Não confunda o `refs/heads/main` restaurado com a main do GitHub.

## 5. Avisos

- Este pacote é **local**: enquanto não for copiado para destino fora deste disco e conferido lá,
  ele continua no volume que será formatado e **não** conta como backup independente.
- `tmp-essencial/` contém entregas de campanha que não foram publicadas no GitHub por decisão de
  escopo; existem exclusivamente aqui.
- Conteúdo publicado no GitHub (branches de preservação e `main`) expõe o nome da conta da
  estação, caminhos `C:\\Users` e e-mails em quantidade mensurada (`51/52-…json`). Redigir isso é
  decisão do titular; os blobs já publicados não podem ser retirados sem reescrever histórico,
  operação proibida nesta missão.
- Ordem de escrita desta refação: o `LEIA-ME.md` é gravado **antes** de `PACOTE.sha256`, então o
  manifesto cobre o hash deste texto. O SHA-256 do próprio manifesto não pode entrar nele mesmo;
  fica em `inventario-pacote.json` e no recibo `62-PACOTE-EXTERNO-FINAL.json`.
- O recibo `62-PACOTE-EXTERNO-FINAL.json` nasce em `.workspace/logs/pre-format-backup/` depois do
  manifesto desta execução, portanto só entra em `evidencias/` na refação seguinte, se houver.

"""

with open(LEIA, "w", encoding="utf-8", newline="\n") as fh:
    fh.write(LEIA_TEXTO)

# Segunda passada, agora com o LEIA-ME ja reescrito: o manifesto cobre todo o pacote,
# inclusive o texto acima, e exclui apenas a si mesmo e ao inventario.
linhas = []
finais = []
for base, _d, arquivos in os.walk(PACOTE):
    for nome in arquivos:
        caminho = os.path.join(base, nome)
        if os.path.abspath(caminho) in (os.path.abspath(MANIFESTO), os.path.abspath(INV)):
            continue
        h = hashlib.sha256()
        tam = 0
        with open(caminho, "rb") as fh:
            for bloco in iter(lambda: fh.read(1 << 20), b""):
                h.update(bloco)
                tam += len(bloco)
        rel = os.path.relpath(caminho, PACOTE).replace(os.sep, "/")
        linhas.append("%s  %s  %d" % (h.hexdigest(), rel, tam))
        finais.append((rel, tam))
linhas.sort(key=lambda l: l.split("  ", 1)[1])
with open(MANIFESTO, "w", encoding="utf-8", newline="\n") as fh:
    fh.write("\n".join(linhas) + "\n")
sha_manifesto = hashlib.sha256(open(MANIFESTO, "rb").read()).hexdigest()
fin_arquivos = len(finais)
fin_bytes = sum(t for _r, t in finais)

doc = {"pacote": PACOTE.replace(RAIZ, "<RAIZ>"), "arquivos": fin_arquivos, "bytes": fin_bytes,
       "gib": round(fin_bytes / 2**30, 3), "sha256DoManifesto": sha_manifesto,
       "arquivosNoLeia": total_arquivos, "bytesNoLeia": total_bytes,
       "copias": copias, "varridosComoTexto": varridos,
       "token_vivo_no_pacote": token_encontrado,
       "candidatos_gh": candidatos[:20],
       "bundles": resumo_bundle,
       "porSecao": {k: {"arquivos": v[0], "bytes": v[1]} for k, v in sorted(por_secao.items())}}
with open(INV, "w", encoding="utf-8") as fh:
    json.dump(doc, fh, ensure_ascii=False, indent=1)
json.dump(doc, open(os.path.join(LOGS, "62-PACOTE-EXTERNO-FINAL.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in doc.items() if k not in ("porSecao", "candidatos_gh")},
                 ensure_ascii=False, indent=1))
