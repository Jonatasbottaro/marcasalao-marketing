"""K.10 — os arquivos de `schemas/` descrevem o que o mecanismo realmente emite.

Três asserções, nesta ordem:

  1. Cada schema é JSON bem-formado e autocontido (tem `$schema`, `$id`, `title`, `description`).
  2. Os documentos que o PRÓPRIO driver produz num sandbox sintético validam contra o schema
     correspondente. O exemplar não foi copiado de um log: é gerado aqui, com o mesmo padrão das
     suítes `worktree`/`contabilidade` (subprocesso contra o candidato, fixture sob TMPBASE).
  3. O validador embutido não é decorativo: entradas deliberadamente erradas são recusadas.
     Sem este bloco, "todos os exemplares validam" seria compatível com um validador que não
     valida nada.

O validador é uma reimplementação mínima do subset do draft-07 que os schemas usam — `type`,
`required`, `properties`, `additionalProperties`, `const`, `enum`, `pattern`, `items`, `minimum`,
`minItems` — e propositalmente NÃO depende de `jsonschema`: a estação limpa onde o mecanismo tem de
inicializar não tem essa biblioteca **[medido: ModuleNotFoundError na estação]**. Um contrato que
só se confere com um pacote de terceiros instalado à mão não é portável.
"""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SUITE_42 = os.path.join(HERE, "test_qoder_continuity.py")
TOOLS = os.path.dirname(HERE)
SCHEMAS = os.path.join(os.path.dirname(TOOLS), "schemas")
DRIVER = os.path.join(TOOLS, "qoder_continuity.py")
CP_FIXTURE = os.path.join(HERE, "fixtures", "control-plane.sintetico.json")

import importlib.util  # noqa: E402  (depois de HERE, para resolver a suíte-mãe)

_spec = importlib.util.spec_from_file_location("ctx_suite_k10s", SUITE_42)
CTX = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(CTX)
TMPBASE = CTX.TMPBASE
CANDIDATE = CTX.CANDIDATE

PALAVRAS_USADAS = {"type", "required", "properties", "additionalProperties", "const", "enum",
                   "pattern", "items", "minimum", "minItems"}


def validar(schema: dict, valor, caminho: str = "$") -> list[str]:
    """Confere um documento contra o subset do draft-07. Retorna a lista de violações."""
    errs: list[str] = []
    t = schema.get("type")
    if t is not None:
        tipos = t if isinstance(t, list) else [t]
        if not any(corresponde_tipo(valor, x) for x in tipos):
            errs.append(f"{caminho}: tipo esperado {tipos}, observado "
                        f"{nome_tipo(valor)}")
            return errs
    if "const" in schema and valor != schema["const"]:
        errs.append(f"{caminho}: valor deve ser {schema['const']!r}, observado {valor!r}")
    if "enum" in schema:
        permitidos = schema["enum"]
        if valor not in permitidos and not (valor is None and None in permitidos):
            errs.append(f"{caminho}: {valor!r} fora do enum {permitidos}")
    if isinstance(valor, str) and "pattern" in schema:
        if not re.search(schema["pattern"], valor):
            errs.append(f"{caminho}: {valor!r} não casa com o padrão do contrato")
    if isinstance(valor, (int, float)) and not isinstance(valor, bool):
        if "minimum" in schema and valor < schema["minimum"]:
            errs.append(f"{caminho}: {valor} < mínimo {schema['minimum']}")
    if isinstance(valor, list):
        if "minItems" in schema and len(valor) < schema["minItems"]:
            errs.append(f"{caminho}: menos de {schema['minItems']} elemento(s)")
        if "items" in schema and isinstance(schema["items"], dict) and schema["items"]:
            for n, item in enumerate(valor):
                errs += validar(schema["items"], item, f"{caminho}[{n}]")
    if isinstance(valor, dict):
        for k in schema.get("required", []):
            if k not in valor:
                errs.append(f"{caminho}: chave obrigatória ausente `{k}`")
        props = schema.get("properties") or {}
        for k, sub in props.items():
            if k in valor:
                errs += validar(sub, valor[k], f"{caminho}.{k}")
        ap = schema.get("additionalProperties")
        if ap is False:
            extras = sorted(set(valor) - set(props))
            if extras:
                errs.append(f"{caminho}: propriedade(s) não prevista(s) {extras}")
        elif isinstance(ap, dict):
            for k, v in valor.items():
                if k not in props:
                    errs += validar(ap, v, f"{caminho}.{k}")
    return errs


def corresponde_tipo(v, nome: str) -> bool:
    if nome == "object":
        return isinstance(v, dict)
    if nome == "array":
        return isinstance(v, list)
    if nome == "string":
        return isinstance(v, str)
    if nome == "boolean":
        return isinstance(v, bool)
    if nome == "integer":
        return isinstance(v, int) and not isinstance(v, bool)
    if nome == "number":
        return isinstance(v, (int, float)) and not isinstance(v, bool)
    if nome == "null":
        return v is None
    return True


def nome_tipo(v) -> str:
    return type(v).__name__


def ler(nome_schema: str) -> dict:
    with open(os.path.join(SCHEMAS, nome_schema), encoding="utf-8") as fh:
        return json.load(fh)


class Base(unittest.TestCase):
    """Sandbox sintético por teste, desmontado no teardown (padrão da casa)."""

    def setUp(self):
        os.makedirs(TMPBASE, exist_ok=True)
        self.tmp = tempfile.mkdtemp(prefix="k10s-", dir=TMPBASE)
        self.state = os.path.join(self.tmp, "state")
        self.repo = os.path.join(self.tmp, "checkout")
        for d in (self.state, self.repo):
            os.makedirs(d, exist_ok=True)
        self.escreve(os.path.join(self.repo, ".git", "config"),
                     '[core]\n\tbare = false\n[remote "origin"]\n\turl = '
                     'https://github.com/sintetico/contrato.git\n')
        self.escreve(os.path.join(self.repo, "prova.txt"), "conteudo sintetico\n")
        self.escreve(os.path.join(self.repo, "evidencias", "ev.md"), "evidencia sintetica\n")
        self.cp = os.path.join(self.tmp, "control-plane.json")
        shutil.copyfile(CP_FIXTURE, self.cp)

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def escreve(self, path, text):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
        return path

    def drive(self, args):
        env = dict(os.environ)
        env.pop("QODER_CONTROL_PLANE", None)
        env["QODER_CONTROL_PLANE"] = self.cp
        p = subprocess.run([sys.executable, CANDIDATE or DRIVER, "--root", self.state]
                           + list(args) + ["--raiz", self.repo],
                           capture_output=True, text=True, encoding="utf-8", errors="replace",
                           cwd=self.repo, env=env, timeout=180)
        return p.returncode, p.stdout, p.stderr

    def le(self, *partes):
        with open(os.path.join(self.state, *partes), encoding="utf-8") as fh:
            return fh.read()


class TestIntegridadeDosSchemas(unittest.TestCase):
    NOMES = (
        "qoder-foundation-state.schema.json",
        "qoder-foundation-backlog.schema.json",
        "qoder-foundation-blockers.schema.json",
        "qoder-foundation-attestation.schema.json",
        "qoder-foundation-attestation-revocation.schema.json",
        "qoder-foundation-history.schema.json",
        "qoder-foundation-control-plane.schema.json",
        "qoder-foundation-runlock.schema.json",
        "qoder-continuity-runner-report.schema.json",
    )

    def test_s01_arquivos_existem_e_sao_json(self):
        faltando = [n for n in self.NOMES if not os.path.isfile(os.path.join(SCHEMAS, n))]
        self.assertEqual(faltando, [], f"`schemas/` sem {len(faltando)} contrato(s)")
        for n in self.NOMES:
            with self.subTest(schema=n):
                doc = ler(n)
                self.assertEqual(doc.get("$schema"), "http://json-schema.org/draft-07/schema#")
                self.assertTrue(doc.get("$id"), n)
                self.assertTrue(doc.get("title"), n)
                self.assertTrue(doc.get("description"), n)

    def test_s02_usam_apenas_o_subset_validavel(self):
        """Um schema com palavra-chave que o validador embutido não implementa seria falso-verde."""
        MAPAS_DE_NOME = ("properties", "x-ordem-observada")

        def varre(no, arquivo, caminho="$", eh_schema=True):
            if isinstance(no, dict):
                for k, v in no.items():
                    if not eh_schema:
                        varre(v, arquivo, f"{caminho}/{k}", eh_schema=True)
                        continue
                    if k.startswith("x-") or k in ("$schema", "$id", "title", "description"):
                        continue
                    if k not in PALAVRAS_USADAS:
                        desconhecidas.add((arquivo, caminho, k))
                    # `properties` mapeia NOME -> schema; `items`/`additionalProperties` são schema
                    varre(v, arquivo, f"{caminho}/{k}", eh_schema=(k != "properties"))
            elif isinstance(no, list):
                for i, v in enumerate(no):
                    varre(v, arquivo, f"{caminho}[{i}]", eh_schema=False)

        desconhecidas: set = set()
        for n in self.NOMES:
            varre(ler(n), n)
        self.assertEqual(sorted(desconhecidas), [],
                         "schema usa palavra-chave que o validador do clone limpo não entende")

    def test_s03_nenhum_dado_de_estacao_dentro_do_schema(self):
        """O schema é versionável: não pode carregar caminho, host ou ID real de estação."""
        padroes = (
            # unidade local (`C:/` ou `C:\`). O lookbehind deixa o `s://` de uma URL fora: o
            # `$id` dos schemas é um https nosso, não um caminho de máquina.
            re.compile(r"(?<![A-Za-z0-9])[A-Za-z]:[\\/]"),
            re.compile(r"\busers\b", re.I),
            re.compile(r"\busuario\b", re.I),
            re.compile(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}"),
        )
        sujas = []
        for n in self.NOMES:
            txt = open(os.path.join(SCHEMAS, n), encoding="utf-8").read()
            for p in padroes:
                if p.search(txt):
                    sujas.append((n, p.pattern))
        # não-vacuidade: o detector precisa pegar um caminho de máquina plantado de propósito
        plantado = '{"worktree": "C:\\\\\\\\Marketing\\\\\\\\checkout", "host": "Usuario"}'
        self.assertTrue(any(p.search(plantado) for p in padroes),
                        "o detector de identidade de estação não detecta um caminho plantado")
        self.assertFalse(any(p.search('{"$id": "https://marcasalao.com.br/schemas/x"}')
                             for p in padroes),
                         "o detector confunde URL com caminho de máquina")
        self.assertEqual(sujas, [], f"schema com identidade de estação: {sujas}")


class TestPlanoDeControle(Base):
    def test_s04_fixture_versionada_valida(self):
        with open(CP_FIXTURE, encoding="utf-8") as fh:
            doc = json.load(fh)
        self.assertEqual(validar(ler("qoder-foundation-control-plane.schema.json"), doc), [])

    def test_s05_ids_sao_sinteticos(self):
        """A única atestação de identidade autorizada a entrar no Git é declaradamente falsa."""
        with open(CP_FIXTURE, encoding="utf-8") as fh:
            doc = json.load(fh)
        for chave in ("oldAutomationId", "newAutomationId"):
            self.assertTrue(str(doc.get(chave, "")).startswith("SINTETICO-"),
                            f"{chave} não é sintético: {doc.get(chave)!r}")


class TestDocumentosDoDriver(Base):
    """Cada documento nasce de um comando real do candidato e é conferido contra o schema."""

    def _st(self):
        # state-write sob lock: sem trava o driver recusa por posse, não por formato.
        rc, out, err = self.drive(["lock-acquire", "--session-id", "sintetica-s",
                                   "--run-id", "sintetica-r", "--task-id", "T-001",
                                   "--attempt-id", "sintetica-a"])
        self.assertEqual(rc, 0, (rc, out, err))
        payload = {"schema": "qoder-foundation/state@1", "ownerSessionId": "sintetica-s",
                   "ownerRunId": "sintetica-r", "branch": "integration/sintetica",
                   "head": "0" * 40, "worktree": ".workspace/worktrees/sintetica",
                   "taskId": "T-001", "attemptId": "sintetica-a", "outcome": "noop",
                   "changedFiles": [], "testsRun": [], "evidence": [], "partialWork": "nenhum",
                   "nextEligible": "T-002", "lockReleased": False}
        rc, out, err = self.drive(["state-write", "--json", json.dumps(payload),
                                   "--lock-root", self.state])
        self.assertEqual(rc, 0, (rc, out, err))
        return json.loads(self.le("CURRENT-STATE.json"))

    def test_s06_state_valida(self):
        self.assertEqual(validar(ler("qoder-foundation-state.schema.json"), self._st()), [])

    def test_s07_backlog_valida(self):
        it = lambda i, deps=None: {  # noqa: E731
            "id": i, "sourceId": "SRC-" + i, "title": "t " + i, "description": "d",
            "priority": "P0", "status": "pending", "dependencies": deps or [],
            "acceptanceCriteria": ["c"], "evidence": [], "requiredTests": ["t"],
            "ownership": "automation", "authorization": "autonomous", "attempts": [],
            "blocker": None, "lastUpdatedUtc": ""}
        bl = {"schema": "qoder-foundation/backlog@1", "sequence": {"T-001": 1, "T-002": 2},
              "items": [it("T-001"), it("T-002", ["T-001"])]}
        arq = self.escreve(os.path.join(self.tmp, "backlog.json"), json.dumps(bl))
        rc, out, err = self.drive(["backlog-validate", "--file", arq])
        self.assertEqual(rc, 0, (rc, out, err))
        self.assertEqual(validar(ler("qoder-foundation-backlog.schema.json"), bl), [])

    def test_s08_blockers_validam(self):
        rc, out, err = self.drive(["breaker-record", "--category", "dependencia-ausente",
                                   "--task-id", "T-002", "--cause", "causa-sintetica",
                                   "--relevant-state", "pending",
                                   "--evidence-class", "log-de-run", "--blocking-dep", "T-001"])
        self.assertEqual(rc, 0, (rc, out, err))
        doc = json.loads(self.le("BLOCKERS.json"))
        self.assertEqual(validar(ler("qoder-foundation-blockers.schema.json"), doc), [])
        self.assertEqual(doc["circuit"]["state"], "CLOSED", doc["circuit"])

    def test_s09_attestation_e_revogacao_validam(self):
        self.escreve(os.path.join(self.repo, "evidencias", "prova.md"), "evidencia\n")
        rc, out, err = self.drive(["attest-write", "--supervisor-session-id", "sup-sintetica",
                                   "--workspace-id", "sintetico-ws",
                                   "--evidence-ref", "evidencias/prova.md",
                                   "--old-automation-revision", "2"])
        self.assertEqual(rc, 0, (rc, out, err))
        at = json.loads(self.le("CONTROL-PLANE-ATTESTATION.json"))
        self.assertEqual(validar(ler("qoder-foundation-attestation.schema.json"), at), [])
        rc, out, err = self.drive(["attest-revoke", "--reason", "motivo-sintetico",
                                   "--by-session-id", "sintetica-s"])
        self.assertEqual(rc, 0, (rc, out, err))
        rv = json.loads(self.le("CONTROL-PLANE-ATTESTATION.revoked.json"))
        self.assertEqual(validar(ler("qoder-foundation-attestation-revocation.schema.json"), rv),
                         [])
        # a revogação não apaga a atestação: é isso que faz `attest-verify` dizer "revogada"
        self.assertTrue(os.path.exists(os.path.join(self.state,
                                                   "CONTROL-PLANE-ATTESTATION.json")))

    def test_s10_history_valida(self):
        self.escreve(os.path.join(self.repo, "evidencias", "hist.md"), "evidencia\n")
        rec = {"schemaVersion": 2, "eventId": "sintetico-1", "eventType": "final",
               "runId": "sintetica-r", "sessionId": "sintetica-s", "taskId": "T-001",
               "attemptId": "sintetica-a", "result": "VALIDATED",
               "at": "2026-12-08T12:00:00.000Z", "evidence": ["evidencias/hist.md"],
               "verdict": "sintetico"}
        rc, out, err = self.drive(["history-append", "--json", json.dumps(rec)])
        self.assertEqual(rc, 0, (rc, out, err))
        linha = self.le("RUN-HISTORY.jsonl").splitlines()[0]
        doc = json.loads(linha)
        self.assertEqual(validar(ler("qoder-foundation-history.schema.json"), doc), [])
        self.assertEqual(doc["contract"], "qoder-foundation/history@2")

    def test_s11_runner_report_valida(self):
        rel = os.path.join(self.tmp, "runner.json")
        p = subprocess.run([sys.executable, os.path.join(TOOLS, "continuity_runner.py"),
                            "--suite", os.path.join(HERE, "test_qoder_continuity_higiene.py"),
                            "--mode", "regressao", "--report", rel],
                           capture_output=True, text=True, encoding="utf-8", errors="replace",
                           cwd=os.path.dirname(TOOLS), timeout=900)
        self.assertTrue(os.path.isfile(rel), (p.returncode, p.stdout[-400:]))
        doc = json.load(open(rel, encoding="utf-8"))
        self.assertEqual(validar(ler("qoder-continuity-runner-report.schema.json"), doc), [])
        # invariante aritmético do contrato, conferido no exemplar real
        self.assertEqual(doc["passed"],
                         doc["total"] - doc["failed"] - doc["errors"] - doc["skipped"], doc)

    def test_s12_runlock_e_texto_com_as_sete_chaves(self):
        """RUN.lock não é JSON; o contrato é o formato `chave: valor` linha a linha."""
        rc, out, err = self.drive(["lock-acquire", "--session-id", "sintetica-s",
                                   "--run-id", "sintetica-r", "--task-id", "T-001",
                                   "--attempt-id", "sintetica-a"])
        self.assertEqual(rc, 0, (rc, out, err))
        txt = self.le("RUN.lock")
        self.assertNotEqual(txt.strip()[:1], "{", "o lock deixou de ser texto")
        campos = {}
        for linha in txt.splitlines():
            if ":" in linha:
                k, v = linha.split(":", 1)
                campos[k.strip()] = v.strip(":| ")
        schema = ler("qoder-foundation-runlock.schema.json")
        faltando = [k for k in schema["required"] if k not in campos]
        self.assertEqual(faltando, [], f"lock sem as chaves do contrato: {faltando}")
        self.assertEqual(sorted(set(campos) - set(schema["required"])), [],
                         f"lock com chave fora do contrato: {sorted(set(campos))}")


class TestValidadorNaoVazio(Base):
    """Controle negativo: o validador tem de recusar o que o contrato recusa."""

    def test_s13_recusa_violacoes_conhecidas(self):
        st = ler("qoder-foundation-state.schema.json")
        valido = {"schema": "qoder-foundation/state@1", "updatedAtUtc":
                  "2026-12-08T12:00:00.000Z", "ownerSessionId": "s", "ownerRunId": "r",
                  "branch": "b", "head": "0" * 40, "worktree": "w", "taskId": "T", "attemptId": "a",
                  "outcome": "noop", "changedFiles": [], "testsRun": [], "evidence": [],
                  "partialWork": "p", "nextEligible": "n", "lockReleased": False}
        self.assertEqual(validar(st, valido), [])
        casos = [
            ("schema trocado", {**valido, "schema": "qoder-foundation/state@2"}),
            ("outcome fora do enum", {**valido, "outcome": "in_progress"}),
            ("chave obrigatória ausente", {k: v for k, v in valido.items() if k != "attemptId"}),
            ("timestamp sem o padrão", {**valido, "updatedAtUtc": "2026-12-08 12:00"}),
            ("head com hash curto", {**valido, "head": "abc"}),
            ("lista como string", {**valido, "changedFiles": "prova.txt"}),
        ]
        for rotulo, doc in casos:
            with self.subTest(caso=rotulo):
                self.assertTrue(validar(st, doc), f"o validador aceitou: {rotulo}")

    def test_s14_recusa_enum_e_const_em_outros_contratos(self):
        bk = {"schema": "qoder-foundation/backlog@1", "sequence": {"T-001": 1},
              "items": [{"id": "T-001", "sourceId": "S", "title": "t", "description": "d",
                         "priority": "P0", "status": "quase-pronto", "dependencies": [],
                         "acceptanceCriteria": [], "evidence": [], "requiredTests": [],
                         "ownership": "automation", "authorization": "inventada",
                         "attempts": [], "blocker": None, "lastUpdatedUtc": ""}]}
        errs = validar(ler("qoder-foundation-backlog.schema.json"), bk)
        texto = " | ".join(errs)
        self.assertIn("status", texto)
        self.assertIn("authorization", texto)
        self.assertIn("aceite", texto.replace("acceptanceCriteria", "aceite"))
        hi = {"schemaVersion": 2, "eventId": "e", "eventType": "final", "runId": "r",
              "sessionId": "s", "at": "2026-12-08T12:00:00.000Z", "result": "concluído"}
        self.assertTrue(validar(ler("qoder-foundation-history.schema.json"), hi),
                        "result em minúscula passou: o enum do histórico não está sendo aplicado")


if __name__ == "__main__":
    sys.exit(unittest.main(verbosity=2))
