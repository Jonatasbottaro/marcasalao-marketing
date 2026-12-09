"""Gera o candidato portável `qoder_continuity.py` a partir do `qf.py` homologado.

Cada patch é ancorada em texto único do arquivo-fonte; se uma âncora não bater exatamente o
número esperado de ocorrências, o script aborta sem escrever. Isso mantém a origem auditável e
impede reescrita acidental do mecanismo (QODER-05, ETAPA G.2).
"""
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
SRC = os.path.join(RAIZ, ".workspace", "logs", "qoder-foundation", "continuity", "qf.py")
OUT = os.path.join(HERE, "..", "staging", "tools", "qoder_continuity.py")
QF_SHA = "6f06639afd5e83a0922b8cb3700d4e459702c1c8d4422715d37637e05db15d6e"

PATCHES = []


def patch(name, old, new, count=1):
    PATCHES.append((name, old, new, count))


# ---------------------------------------------------------------- P1 proveniência
patch(
    "P1-docstring",
    '"""Fundação QODER-02 — mecanismos auxiliares de continuidade e concorrência.',
    '"""QODER-05 — driver de continuidade portável (candidato a `tools/qoder_continuity.py`).\n'
    "\n"
    "Origem: derivação literal de `.workspace/logs/qoder-foundation/continuity/qf.py`\n"
    "(SHA-256 " + QF_SHA + "), gerada por `.workspace/logs/qoder-context/evidencias/\n"
    "build_candidate.py`. O comportamento homologado das missões QODER-02/03/04 foi preservado;\n"
    "quatro patches mínimas foram aplicadas, cada uma ancorada em texto único do arquivo-fonte:\n"
    "  P1 `raiz`: `--raiz` deixa de defaultar para o diretório de trabalho e passa a ser resolvido\n"
    "     pelo checkout principal (reconhece worktree via `.git` arquivo), com recusa explícita\n"
    "     quando não resolvível. Fecha o caminho fail-open em que `domain-check` procurava as\n"
    "     travas do domínio anterior relativo ao CWD e reportava CLEAR sem tê-las visto.\n"
    "  P2 `plano de controle`: identificadores locais de automação e caminhos do domínio de\n"
    "     execução anterior saem do código permanente. Resolução: flag > `$QODER_CONTROL_PLANE` >\n"
    "     `<root>/control-plane.json`. Sem resolução, os comandos que dependem deles RECUSAM.\n"
    "  P3 `confinamento`: toda referência a arquivo do projeto é validada dentro de `<raiz>` ou\n"
    "     do `--root`, rejeitando caminho absoluto externo e `..` em referência relativa.\n"
    "  P4 `classificação`: `breaker-record --classification prevista` registra expiração prevista\n"
    "     de atestação sem alimentar o limiar do circuito, preservando o fail-closed.\n"
    "\n"
    "Escopo: infraestrutura AUXILIAR da automação (missões QODER-02/QODER-03). Não implementa\n"
    "funcionalidade do produto Marca Salão, não toca em TaskFlow, não toca no ledger do plugin,\n"
    "não publica, não agenda, não consome API.",
)

# ---------------------------------------------------------------- P2 plano de controle
patch(
    "P2-constantes",
    'OLD_AUTOMATION_ID = "5d018f81-f900-4e98-92f3-77791a119f64"\n'
    'NEW_AUTOMATION_ID = "83157160-3b31-4121-8ed6-71270fcf8f30"',
    "# P2: identificador de job é ESTADO DE ESTAÇÃO (o UUID local do agendador), não contrato\n"
    "# permanente. Em outra estação o valor é outro; quem precisa dele resolve pelo plano de\n"
    "# controle e o driver recusa quando não consegue resolver.\n"
    "OLD_AUTOMATION_ID = None\n"
    "NEW_AUTOMATION_ID = None\n"
    'CONTROL_PLANE_ENV = "QODER_CONTROL_PLANE"\n'
    'CONTROL_PLANE_NAME = "control-plane.json"\n'
    "# Comandos cujo veredito depende de qual automação é a antiga/nova desta estação.\n"
    'CP_REQUIRED = {\n'
    '    "attest-write": ("old_automation_id", "new_automation_id"),\n'
    '    "attest-verify": ("old_automation_id",),\n'
    '    "domain-check": ("old_automation_id",),\n'
    '    "gate-check": ("old_automation_id",),\n'
    "}",
)

patch(
    "P2-locks-legados",
    'OLD_LOCKS = (\n'
    '    (".workspace/tmp/r42/RUN.lock", "automação 5d018f81 (R4.2)"),\n'
    '    (".workspace/tmp/r42/RUN.lock.orphan-2026-12-07T1111Z.txt", "trava órfã preservada da R4.2"),\n'
    ")",
    "# P2: quais travas pertenciam ao domínio de execução anterior também é fato de estação.\n"
    "# O valor desta estação vive em `<root>/control-plane.json` (`legacyLocks`). Vazio por\n"
    "# padrão: sem plano de controle, `domain-check` recusa antes de olhar qualquer caminho.\n"
    "OLD_LOCKS: tuple = ()",
)

patch(
    "P2-domain-locks",
    "    for rel, label in OLD_LOCKS:",
    "    for rel, label in (a.legacy_locks or OLD_LOCKS):",
)

patch(
    "P2-default-old-id",
    'p.add_argument("--old-automation-id", default=OLD_AUTOMATION_ID)',
    'p.add_argument("--old-automation-id", default=OLD_AUTOMATION_ID,\n'
    '                   help="omitido = resolvido pelo plano de controle da estação")',
    count=4,
)

patch(
    "P2-default-new-id",
    'p.add_argument("--new-automation-id", default=NEW_AUTOMATION_ID)',
    'p.add_argument("--new-automation-id", default=NEW_AUTOMATION_ID,\n'
    '                   help="omitido = resolvido pelo plano de controle da estação")',
)

# ---------------------------------------------------------------- P1 resolução de raiz
patch(
    "P1-common",
    "    def common(p):\n"
    '        p.add_argument("--raiz", default=os.path.abspath("."), help="raiz do projeto (git rev-parse)")',
    "    def common(p):\n"
    '        p.add_argument("--raiz", default=None,\n'
    '                      help="raiz do projeto; omitido = checkout principal resolvido por .git " \n'
    '                           "(nunca o diretório de trabalho cru)")\n'
    '        p.add_argument("--control-plane",\n'
    '                      help="json desta estação com oldAutomationId, newAutomationId e legacyLocks")',
)

# ---------------------------------------------------------------- P1/P2/P3 runtime
patch(
    "P-runtime",
    "def build_parser() -> argparse.ArgumentParser:",
    "# ------------------------------------------- P1/P2/P3: resolução explícita de contexto\n"
    "\n"
    "def discover_root(start=None):\n"
    '    """Raiz = checkout principal. Worktree tem `.git` arquivo; sobe para o repositório comum.\n'
    "\n"
    "    Não usa subprocess: o driver continua stdlib puro e funciona sem o executável `git` no\n"
    "    PATH. Devolve None quando nenhum `.git` é encontrado, em vez de aceitar o CWD calado.\n"
    '    """\n'
    "    d = os.path.realpath(start or os.getcwd())\n"
    "    hops = 0\n"
    "    while hops < 8:\n"
    '        git = os.path.join(d, ".git")\n'
    "        if os.path.exists(git):\n"
    "            if os.path.isfile(git):\n"
    "                try:\n"
    '                    with open(git, encoding="utf-8") as fh:\n'
    "                        text = fh.read()\n"
    '                except OSError:\n'
    "                    return None\n"
    '                if "gitdir:" not in text:\n'
    "                    return d\n"
    "                g = text.split(\"gitdir:\", 1)[1].strip().replace(\"\\\\\", \"/\")\n"
    '                cut = g.find("/.git/")\n'
    "                if cut <= 0:\n"
    "                    return d\n"
    "                d = os.path.realpath(g[:cut])\n"
    "                hops += 1\n"
    "                continue\n"
    "            return d\n"
    "        parent = os.path.dirname(d)\n"
    "        if parent == d:\n"
    "            return None\n"
    "        d = parent\n"
    "        hops += 1\n"
    "    return None\n"
    "\n"
    "\n"
    "def inside_any(bases, path):\n"
    '    """True se `path` resolve dentro de alguma base autorizada (P3)."""\n'
    "    for b in bases:\n"
    "        if not b:\n"
    "            continue\n"
    "        rb = os.path.realpath(b)\n"
    "        rp = os.path.realpath(path)\n"
    "        if rp == rb or rp.startswith(rb + os.sep):\n"
    "            return True\n"
    "    return False\n"
    "\n"
    "\n"
    "def root_file_exists(raiz, ref, extra=()):\n"
    '    """Referência de projeto: relativo à raiz sem `..`, ou absoluto dentro das bases (P3)."""\n'
    "    if not ref:\n"
    "        return False\n"
    "    slashed = str(ref).replace(\"\\\\\", \"/\")\n"
    "    if os.path.isabs(ref) or slashed.startswith((\"/\", \"//\")) or len(slashed) > 1 and slashed[1] == \":\":\n"
    "        return inside_any([raiz, *extra], ref) and os.path.exists(ref)\n"
    '    if ".." in slashed.split("/"):\n'
    "        return False\n"
    "    p = os.path.join(raiz, slashed.replace(\"/\", os.sep))\n"
    "    return inside_any([raiz, *extra], p) and os.path.exists(p)\n"
    "\n"
    "\n"
    "def load_control_plane(a):\n"
    '    """Plano de controle da estação: flag > `$QODER_CONTROL_PLANE` > `<root>/control-plane.json`."""\n'
    "    cands = []\n"
    "    if getattr(a, \"control_plane\", None):\n"
    "        cands.append(a.control_plane)\n"
    "    env = os.environ.get(CONTROL_PLANE_ENV)\n"
    "    if env:\n"
    "        cands.append(env)\n"
    "    cands.append(os.path.join(a.root, CONTROL_PLANE_NAME))\n"
    "    for c in cands:\n"
    "        if c and os.path.exists(c):\n"
    "            r = read_json(c)\n"
    "            if r.get(\"ok\") and isinstance(r.get(\"data\"), dict):\n"
    "                return r[\"data\"], c\n"
    "            return {\"erro\": f\"plano-ilegivel: {c}\"}, c\n"
    "    return None, None\n"
    "\n"
    "\n"
    "def apply_control_plane(a):\n"
    '    """Preenche o que a CLI não informou. Devolve lista de problemas (vazio = ok)."""\n'
    "    cp, cp_path = load_control_plane(a)\n"
    "    a.controlPlanePath = cp_path\n"
    "    if cp and cp.get(\"erro\"):\n"
    "        return [cp[\"erro\"]]\n"
    "    cp = cp or {}\n"
    '    if hasattr(a, "old_automation_id") and a.old_automation_id is None:\n'
    '        a.old_automation_id = cp.get(\"oldAutomationId\")\n'
    '    if getattr(a, "new_automation_id", None) is None:\n'
    '        a.new_automation_id = cp.get(\"newAutomationId\")\n'
    "    legacy = []\n"
    "    for item in cp.get(\"legacyLocks\") or []:\n"
    "        if isinstance(item, (list, tuple)) and len(item) == 2:\n"
    "            legacy.append((item[0], item[1]))\n"
    "        elif isinstance(item, dict) and item.get(\"path\"):\n"
    "            legacy.append((item[\"path\"], item.get(\"label\") or \"trava legada\"))\n"
    "    a.legacy_locks = tuple(legacy)\n"
    "    problems = []\n"
    "    for field in CP_REQUIRED.get(getattr(a, \"cmd\", \"\"), ()):\n"
    "        if not getattr(a, field, None):\n"
    "            problems.append(f\"identificador-nao-resolvido: {field}\")\n"
    "    return problems\n"
    "\n"
    "\n"
    "def prepare_runtime(a, ap):\n"
    '    """Resolve raiz e plano de controle antes de qualquer comando. None = prosseguir."""\n'
    "    if getattr(a, \"raiz\", \"\") == \"\":\n"
    "        ap.error(\"--raiz vazio; aponte o checkout principal\")\n"
    "    if a.raiz is None:\n"
    "        found = discover_root()\n"
    "        if not found:\n"
    "            print(json.dumps({\"result\": \"REFUSED\",\n"
    '                              "reason": "raiz-nao-resolvida",\n'
    '                              "detail\": \"nenhum .git encontrado subindo a partir de \" '
    '+ os.getcwd(),\n'
    '                              "hint\": \"passe --raiz <checkout principal> ou rode de dentro do '
    'repositório\"},\n'
    "                         ensure_ascii=False, indent=2))\n"
    "            return EXIT_REFUSED\n"
    "        a.raiz = found\n"
    "        a.raizSource = \"git-descoberto\"\n"
    "    else:\n"
    "        a.raiz = os.path.realpath(a.raiz)\n"
    "        a.raizSource = \"explicito\"\n"
    "    if not os.path.isdir(a.raiz):\n"
    '        print(json.dumps({"result": "REFUSED", "reason": "raiz-inexistente", "raiz": a.raiz},\n'
    "                         ensure_ascii=False, indent=2))\n"
    "        return EXIT_REFUSED\n"
    "    problems = apply_control_plane(a)\n"
    "    if problems:\n"
    '        print(json.dumps({"result": "REFUSED", "reason": "plano-de-controle-incompleto",\n'
    '                          "problems": problems,\n'
    '                          "searched": [getattr(a, "control_plane", None),\n'
    '                                       os.environ.get(CONTROL_PLANE_ENV),\n'
    '                                       os.path.join(a.root, CONTROL_PLANE_NAME)],\n'
    '                          "hint": "Declare o plano da estação em <root>/control-plane.json '
    'ou por --control-plane.\"},\n'
    "                         ensure_ascii=False, indent=2))\n"
    "        return EXIT_REFUSED\n"
    "    return None\n"
    "\n"
    "\n"
    "# --------------------------------------------------------------------------- CLI\n"
    "\n"
    "\n"
    "def build_parser() -> argparse.ArgumentParser:",
)

patch(
    "P1-main",
    "    a = ap.parse_args(argv)\n"
    "    os.makedirs(a.root, exist_ok=True)\n"
    "    try:",
    "    a = ap.parse_args(argv)\n"
    "    os.makedirs(a.root, exist_ok=True)\n"
    "    refused = prepare_runtime(a, ap)\n"
    "    if refused is not None:\n"
    "        return refused\n"
    "    try:",
)

# ---------------------------------------------------------------- P3 confinamento
patch(
    "P3-att-verify-path",
    "def attestation_verdict(raiz: str, path: str, expect_old_id: str, scope: str) -> dict:\n"
    '    p = path if os.path.isabs(path) else os.path.join(raiz, path.replace("/", os.sep))',
    "def attestation_verdict(raiz: str, path: str, expect_old_id: str, scope: str,\n"
    "                        root: str | None = None) -> dict:\n"
    "    \"\"\"P3: a atestação só é lida se estiver dentro da raiz ou do diretório de estado.\"\"\"\n"
    "    if not path:\n"
    '        return {"valid": False, "problems": ["comprovacao-ausente"], "path": None}\n'
    "    if not root_file_exists(raiz, path, extra=(root,)):\n"
    '        return {"valid": False, "problems": ["comprovacao-fora-da-raiz"], "path": path}\n'
    '    p = path if os.path.isabs(path) else os.path.join(raiz, path.replace("/", os.sep))',
    count=1,
)

patch(
    "P3-verify-attestation-evidence",
    '    ref = str(obj.get("evidenceReference") or "")\n'
    '    if not ref or not os.path.exists(os.path.join(raiz, ref.replace("/", os.sep))):\n'
    '        problems.append("evidencia-ausente-no-disco")',
    '    ref = str(obj.get("evidenceReference") or "")\n'
    "    if not ref or not root_file_exists(raiz, ref):\n"
    '        problems.append("evidencia-ausente-no-disco")',
)

patch(
    "P3-attest-write-evidence",
    '    if not a.evidence_ref or not os.path.exists(os.path.join(a.raiz, a.evidence_ref.replace("/", os.sep))):',
    "    if not a.evidence_ref or not root_file_exists(a.raiz, a.evidence_ref):",
)

patch(
    "P3-attest-verify-call",
    "    v = attestation_verdict(a.raiz, a.attestation, a.old_automation_id, a.attestation_scope)",
    "    v = attestation_verdict(a.raiz, a.attestation, a.old_automation_id, a.attestation_scope,\n"
    "                            root=a.root)",
)

patch(
    "P3-domain-call",
    "            verdict = attestation_verdict(a.raiz, a.attestation, a.old_automation_id,\n"
    "                                          a.attestation_scope)",
    "            verdict = attestation_verdict(a.raiz, a.attestation, a.old_automation_id,\n"
    "                                          a.attestation_scope, root=a.root)",
)

patch(
    "P3-gate-call",
    '        out["attestation"] = attestation_verdict(a.raiz, a.attestation, a.old_automation_id,\n'
    "                                                 a.attestation_scope)",
    '        out["attestation"] = attestation_verdict(a.raiz, a.attestation, a.old_automation_id,\n'
    "                                                 a.attestation_scope, root=a.root)",
)

patch(
    "P3-transition-evidence",
    '        missing = [p for p in it.get("evidence", []) if not os.path.exists(os.path.join(a.raiz, p))]',
    '        missing = [p for p in it.get("evidence", [])\n'
    "                   if not root_file_exists(a.raiz, p, extra=(a.root,))]",
)

patch(
    "P3-breaker-close-evidence",
    '    missing = [p for p in a.evidence_path if not os.path.exists(os.path.join(a.raiz, p))]',
    '    missing = [p for p in a.evidence_path if not root_file_exists(a.raiz, p, extra=(a.root,))]',
)

patch(
    "P3-evidence-record",
    '    """Prova de escrita íntegra: hash do arquivo versionado/log, para o checkpoint."""\n'
    "    p = os.path.join(a.raiz, a.path)",
    '    """Prova de escrita íntegra: hash do arquivo versionado/log, para o checkpoint."""\n'
    "    if not root_file_exists(a.raiz, a.path, extra=(a.root,)):\n"
    '        print(json.dumps({"result": "REFUSED", "reason": "evidencia-fora-da-raiz-ou-ausente",\n'
    '                          "path": a.path}, ensure_ascii=False))\n'
    "        return EXIT_REFUSED\n"
    "    p = os.path.join(a.raiz, a.path.replace(\"/\", os.sep))",
)

patch(
    "P3-domain-legacy-path",
    '        p = os.path.join(a.raiz, rel.replace("/", os.sep))\n'
    "        if os.path.exists(p):",
    '        p = os.path.join(a.raiz, rel.replace("/", os.sep))\n'
    "        if \"..\" in rel.replace(\"\\\\\", \"/\").split(\"/\"):\n"
    '            signals.append({"kind": "lock", "path": p, "label": label,\n'
    '                            "blocking": True,\n'
    '                            "note": "referencia de trava legada com traversal"})\n'
    "            continue\n"
    "        if os.path.exists(p):",
)

# ---------------------------------------------------------------- P4 classificação
patch(
    "P4-breaker-branch",
    "    data[\"blockers\"][fp] = agg\n"
    '    circuit = data["circuit"]\n'
    "    if agg[\"consecutive\"] >= a.threshold:",
    "    data[\"blockers\"][fp] = agg\n"
    '    circuit = data["circuit"]\n'
    "    if getattr(a, \"classification\", \"tecnica\") == \"prevista\":\n"
    "        # Expiração prevista de atestação é condição conhecida do plano de supervisão, não\n"
    "        # falha técnica repetitiva. Continua fail-closed: o bloqueio fica ABERTO (exclui o\n"
    "        # item da seleção) e o comando devolve recusa; apenas o limiar do circuito é\n"
    "        # preservado para não confundir vencimento programado com estagnação.\n"
    "        agg[\"classification\"] = \"prevista\"\n"
    "        agg[\"consecutive\"] = 0\n"
    '        circuit["plannedExpiry"] = {"fingerprint": fp, "taskId": a.task_id,\n'
    '                                    "cause": a.cause, "at": utcnow()}\n'
    "        atomic_write(path, json.dumps(data, ensure_ascii=False, indent=2) + \"\\n\", keep_prev=True)\n"
    '        print(json.dumps({"result": "PLANNED_EXPIRY_RECORDED", "fingerprint": fp,\n'
    '                          "blockerState": "open", "circuit": circuit,\n'
    '                          "note": "expiracao prevista registrada sem abrir o circuito; '
    'renovacao compete ao supervisor interativo"},\n'
    "                         ensure_ascii=False, indent=2))\n"
    "        return EXIT_REFUSED\n"
    "    if agg[\"consecutive\"] >= a.threshold:",
)

patch(
    "P4-breaker-flag",
    '    p.add_argument("--threshold", type=int, default=2)',
    '    p.add_argument("--threshold", type=int, default=2)\n'
    '    p.add_argument("--classification", choices=("tecnica", "prevista"), default="tecnica",\n'
    '                   help="prevista = vencimento programado; nao alimenta o limiar do circuito")',
)


def main():
    src = open(SRC, encoding="utf-8").read()
    digest = hashlib.sha256(src.encode("utf-8")).hexdigest()
    if digest != QF_SHA:
        print(json.dumps({"result": "ABORTED", "reason": "fonte-divergente",
                          "esperado": QF_SHA, "encontrado": digest}, ensure_ascii=False, indent=2))
        return 3
    text = src
    applied = []
    for name, old, new, count in PATCHES:
        n = text.count(old)
        if n != count:
            print(json.dumps({"result": "ABORTED", "reason": "ancora-divergente", "patch": name,
                              "ocorrencias": n, "esperado": count}, ensure_ascii=False, indent=2))
            return 2
        text = text.replace(old, new)
        applied.append({"patch": name, "ocorrencias": n})
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    out_sha = hashlib.sha256(text.encode("utf-8")).hexdigest()
    report = {"result": "GERADO", "origem": SRC, "origemSha256": digest,
              "destino": os.path.normpath(OUT), "patches": applied,
              "linhasOrigem": src.count("\n") + 1, "linhasCandidato": text.count("\n") + 1,
              "candidatoSha256": out_sha,
              "geradoEmUtc": __import__("datetime").datetime.now(
                  __import__("datetime").timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}
    print(json.dumps(report, ensure_ascii=False, indent=2))
    with open(os.path.join(HERE, "candidate-generation.json"), "w", encoding="utf-8") as fh:
        json.dump(report, fh, ensure_ascii=False, indent=2)
    return 0


if __name__ == "__main__":
    sys.exit(main())
