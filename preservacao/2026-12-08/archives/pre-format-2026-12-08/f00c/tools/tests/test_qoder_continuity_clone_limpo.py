"""Suíte K.10 — o mecanismo inicializa em clone limpo sem herdar identidade de estação.

Prova executável do critério "mecanismo inicializavel em clone limpo (provado por fixture)" e da
regra de portabilidade do AGENTS.md: o invariante são os **arquivos**, não o caminho nem o estado
vivo de uma máquina.

Método: montar um repositório falso sob `TMPBASE`, copiar **somente** o manifesto versionável
(código, schemas, fixture, docs) e conduzir o driver e o runner a partir dele. O clone não recebe
`state/`, `RUN.lock`, atestação nem `control-plane.json` reais — exatamente a condição de uma
estação nova depois de `git clone`.

Sem `jsonschema`, sem rede, sem executável `git`: o `.git` do clone é um diretório vazio criado à
mão, porque `discover_root` só verifica existência.
"""

from __future__ import annotations

import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

_AQUI = os.path.dirname(os.path.abspath(__file__))
_REPO = os.path.dirname(os.path.dirname(_AQUI))


def _carregar(nome: str, arquivo: str):
    esp = importlib.util.spec_from_file_location(nome, os.path.join(_AQUI, arquivo))
    mod = importlib.util.module_from_spec(esp)
    sys.modules[nome] = mod
    esp.loader.exec_module(mod)
    return mod


# TMPBASE vem da suíte-base: todas as fixtures desta família moram sob o mesmo teto confinado.
_base = _carregar("qc_base_clone", "test_qoder_continuity.py")
TMPBASE = _base.TMPBASE
# O sub-validador do subset draft-07 é o mesmo que confere as demais schemas; reaproveitá-lo aqui
# evita que "conforme ao schema" signifique coisas diferentes em duas suítes.
_sch = _carregar("qc_schemas_clone", "test_continuity_schemas.py")

DRIVER = "tools/qoder_continuity.py"
RUNNER = "tools/continuity_runner.py"
PLANO = "tools/tests/fixtures/control-plane.sintetico.json"
RELATORIO_SCHEMA = "schemas/qoder-continuity-runner-report.schema.json"

# Manifesto da seção 2 de docs/continuidade/INVENTARIO-VERSIONAVEL.md.
MANIFESTO = (
    DRIVER,
    RUNNER,
    PLANO,
    "schemas/qoder-foundation-state.schema.json",
    "schemas/qoder-foundation-backlog.schema.json",
    "schemas/qoder-foundation-blockers.schema.json",
    "schemas/qoder-foundation-attestation.schema.json",
    "schemas/qoder-foundation-attestation-revocation.schema.json",
    "schemas/qoder-foundation-history.schema.json",
    "schemas/qoder-foundation-control-plane.schema.json",
    "schemas/qoder-foundation-runlock.schema.json",
    RELATORIO_SCHEMA,
    "docs/continuidade/README.md",
    "docs/continuidade/CONTRATO-CONTINUIDADE.md",
    "docs/continuidade/INVENTARIO-VERSIONAVEL.md",
    "docs/continuidade/MIGRACAO-E-ROLLBACK.md",
    "docs/operacao/QODER-RUNBOOK.md",
)

# Identidade de estação: nada disso pode atravessar para um clone limpo.
PROIBIDOS = {
    "casa": re.compile(r"(?<![A-Za-z0-9])[A-Za-z]:[\\/]+users", re.I),
    "token": re.compile(r"\bgh[pousr]_[A-Za-z0-9]", re.I),
    "uuid": re.compile(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}", re.I),
}


def ler(caminho: str) -> str:
    with open(caminho, encoding="utf-8") as fh:
        return fh.read()


def qf(clone: str, args, cwd=None, env=None):
    """Executa o driver **do clone**. O plano herdado do ambiente é removido de propósito."""
    medio = os.environ.copy()
    medio.pop("QODER_CONTROL_PLANE", None)
    if env:
        medio.update(env)
    alvo = os.path.join(clone, *DRIVER.split("/"))
    p = subprocess.run([sys.executable, alvo] + list(args), capture_output=True,
                       text=True, cwd=cwd, env=medio)
    return p.returncode, p.stdout, p.stderr


class Base(unittest.TestCase):
    prefixo = "clone-"

    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix=self.prefixo, dir=TMPBASE)
        self.clone = os.path.join(self.tmp, "clone")
        self.state = os.path.join(self.clone, ".workspace", "estado")
        os.makedirs(self.state)
        # .git como diretório: discover_root aceita; nenhum executável git é necessário.
        os.makedirs(os.path.join(self.clone, ".git"))
        self.ausentes = []
        for rel in MANIFESTO:
            src = os.path.join(_REPO, *rel.split("/"))
            if not os.path.isfile(src):
                self.ausentes.append(rel)
                continue
            dst = os.path.join(self.clone, *rel.split("/"))
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copyfile(src, dst)
        # Snapshot de nomes no andar de cima: nada pode aparecer fora do clone.
        self.vizinhos = sorted(os.listdir(os.path.dirname(TMPBASE)))

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def run_json(self, args, cwd=None, env=None):
        code, out, err = qf(self.clone, args, cwd=cwd, env=env)
        try:
            return code, json.loads(out), err
        except json.JSONDecodeError:
            self.fail(f"saída não é JSON (exit {code}): {out!r} stderr={err!r}")

    def mesmo(self, a, b):
        return os.path.realpath(a).lower() == os.path.realpath(b).lower()


class TestManifesto(Base):
    def test_cl01_manifesto_existe_na_arvore_fonte(self):
        """C-l01: o manifesto versionável não aponta para arquivo ausente."""
        self.assertEqual([], self.ausentes,
                         "itens do manifesto inexistentes no checkout de origem")

    def test_cl02_clone_nao_carrega_identidade_de_estacao(self):
        """C-l02: nem UUID de job, nem caminho de casa, nem token atravessam para o clone.

        Varredura dos artefatos NÃO-teste: as suítes contêm os literais do próprio detector de
        vazamento (falso positivo legítimo), por isso ficam fora deste corte.
        """
        achados = []
        for rel in MANIFESTO:
            p = os.path.join(self.clone, *rel.split("/"))
            if not os.path.isfile(p):
                continue
            texto = ler(p)
            for rotulo, padrao in PROIBIDOS.items():
                for m in padrao.finditer(texto):
                    achados.append(f"{rel}: {rotulo} -> {m.group(0)[:40]}")
        self.assertEqual([], achados, "identidade de estação vazou para o clone limpo")

    def test_cl03_detector_de_vazamento_nao_e_vazio(self):
        """C-l03: non-vacuidade de C-l02 — plantar e ver o detector acusar.

        Sem este caso, "zero ocorrências" poderia significar apenas um detector quebrado.
        """
        plantado = os.path.join(self.tmp, "plantado.json")
        with open(plantado, "w", encoding="utf-8") as fh:
            fh.write('{"automationId": "11112222-3333-4444-5555-666677778888",'
                     ' "home": "C:\\\\Users\\\\alguem", "tok": "ghp_ABCDEF"}\n')
        texto = ler(plantado)
        vistos = [r for r, pad in PROIBIDOS.items() if pad.search(texto)]
        self.assertEqual(["casa", "token", "uuid"], sorted(vistos),
                         "o detector deixou de ver ao menos uma das três classes")


class TestRaiz(Base):
    def test_cl04_root_audit_resolve_a_raiz_do_clone(self):
        """C-l04: `--raiz` explícito devolve o clone, com raiz operacional limpa."""
        code, doc, _ = self.run_json(["--root", self.state, "root-audit", "--raiz", self.clone])
        self.assertEqual(0, code, doc)
        self.assertEqual("OK", doc["result"], doc)
        self.assertEqual("explicito", doc["raizSource"])
        self.assertFalse(doc["nestedOperationalTree"])
        self.assertTrue(self.mesmo(self.clone, doc["raiz"]), doc["raiz"])

    def test_cl05_raiz_descoberta_sem_flag_e_o_clone(self):
        """C-l05: sem `--raiz`, o driver descobre o checkout a partir do CWD."""
        code, doc, _ = self.run_json(["--root", self.state, "root-audit"], cwd=self.clone)
        self.assertEqual(0, code, doc)
        self.assertEqual("OK", doc["result"], doc)
        self.assertEqual("git-descoberto", doc["raizSource"])
        self.assertTrue(self.mesmo(self.clone, doc["raiz"]), doc["raiz"])

    def test_cl06_sem_git_proximo_a_descoberta_recusa(self):
        """C-l06: sem `.git` a até 8 saltos, recusa `raiz-nao-resolvida` — nunca o CWD calado."""
        # A fixture mora DENTRO do projeto; sem os 4 níveis abaixo de `orphan`, a subida de 8 saltos
        # alcançaria o `.git` da estação mãe e a recusa não aconteceria.
        orphan = os.path.join(self.tmp, "orphan", "a", "b", "c", "d")
        os.makedirs(orphan)
        code, doc, _ = self.run_json(["--root", self.state, "root-audit"], cwd=orphan)
        self.assertEqual(2, code, doc)
        self.assertEqual("REFUSED", doc["result"])
        self.assertEqual("raiz-nao-resolvida", doc["reason"])
        self.assertIn("hint", doc)
        self.assertIn("detail", doc)

    def test_cl07_a_descoberta_sobe_entao_pinar_raiz_e_obrigatorio(self):
        """C-l07: limite conhecido — a descoberta escapa do diretório atual.

        É a razão mecânica de o runbook exigir `--raiz` explícito dentro de worktree: sem a flag, o
        driver sobe até encontrar um `.git`, e num diretório sem checkout próprio ele pode parar num
        checkout **mais alto** que o atual.
        """
        sub = os.path.join(self.clone, "tools")
        code, doc, _ = self.run_json(["--root", self.state, "root-audit"], cwd=sub)
        self.assertEqual(0, code, doc)
        self.assertNotEqual(os.path.realpath(sub).lower(),
                            os.path.realpath(doc["raiz"]).lower(),
                            "a descoberta devolveu o CWD cru")
        self.assertTrue(self.mesmo(self.clone, doc["raiz"]), doc["raiz"])

    def test_cl08_raiz_inexistente_recusa(self):
        """C-l08: `--raiz` apontando para caminho que não é diretório → recusa, não invenção."""
        code, doc, _ = self.run_json(["--root", self.state, "root-audit",
                                      "--raiz", os.path.join(self.tmp, "nao-existe")])
        self.assertEqual(2, code, doc)
        self.assertEqual("raiz-inexistente", doc["reason"])


class TestPlanoDeControle(Base):
    def test_cl09_domain_check_recusa_sem_plano_da_estacao(self):
        """C-l09: identidade local não existe no clone → recusa auditável, exit 2."""
        code, doc, _ = self.run_json(["--root", self.state, "domain-check", "--raiz", self.clone])
        self.assertEqual(2, code, doc)
        self.assertEqual("REFUSED", doc["result"])
        self.assertEqual("plano-de-controle-incompleto", doc["reason"])
        self.assertIn("identificador-nao-resolvido: old_automation_id", doc["problems"])
        # `searched` é o que torna a recusa conferível: os três lugares desta estação.
        self.assertEqual(3, len(doc["searched"]))
        self.assertIn("control-plane.json", doc["hint"])

    def test_cl10_attest_write_tambem_recusa_sem_escrever(self):
        """C-l10: `attest-write` não inventa UUID; sem plano, recusa antes de gravar."""
        code, doc, _ = self.run_json([
            "--root", self.state, "attest-write", "--raiz", self.clone,
            "--supervisor-session-id", "SINTETICO-sessao", "--workspace-id", "SINTETICO-ws",
            "--evidence-ref", "SINTETICO-ref", "--old-automation-revision", "1"])
        self.assertEqual(2, code, doc)
        self.assertEqual("plano-de-controle-incompleto", doc["reason"])
        self.assertFalse(os.path.exists(
            os.path.join(self.state, "CONTROL-PLANE-ATTESTATION.json")),
            "recusa não pode ter deixado atestação no disco")

    def test_cl11_plano_local_sintetico_destrava(self):
        """C-l11: non-vacuidade de C-l09 — com plano da própria estação, o gate responde.

        Se a recusa viesse de um mecanismo quebrado, um arquivo válido não a removeria.
        """
        shutil.copyfile(os.path.join(self.clone, *PLANO.split("/")),
                        os.path.join(self.state, "control-plane.json"))
        code, doc, _ = self.run_json(["--root", self.state, "domain-check", "--raiz", self.clone,
                                      "--old-job-disabled"])
        self.assertEqual(0, code, doc)
        self.assertEqual("CLEAR", doc["result"], doc)
        self.assertEqual(0, doc["blockingCount"])

    def test_cl12_plano_pelo_env_e_resolvido(self):
        """C-l12: precedência flag > `$QODER_CONTROL_PLANE` > `<root>/control-plane.json` no clone."""
        env_path = os.path.join(self.tmp, "plano-env.json")
        shutil.copyfile(os.path.join(self.clone, *PLANO.split("/")), env_path)
        estado = os.path.join(self.tmp, "estado-env")
        os.makedirs(estado)
        code, doc, _ = self.run_json(["--root", estado, "domain-check", "--raiz", self.clone,
                                      "--old-job-disabled"],
                                     env={"QODER_CONTROL_PLANE": env_path})
        self.assertEqual(0, code, doc)
        self.assertEqual("CLEAR", doc["result"], doc)

    def test_cl13_nada_foi_criado_fora_do_clone(self):
        """C-l13: o clone é autossuficiente — nenhuma escrita escapou para a estação mãe."""
        agora = sorted(os.listdir(os.path.dirname(TMPBASE)))
        self.assertEqual(self.vizinhos, agora,
                         "o run do clone criou ou removeu itens fora de TMPBASE")


class TestRunnerEmCloneLimpo(Base):
    def test_cl14_runner_inicializa_e_grava_relatorio_conforme(self):
        """C-l14: runner roda no clone e o relatório casa o schema **do próprio clone**."""
        suite = os.path.join(self.clone, "tools", "tests", "suite_sintetica_do_clone.py")
        with open(suite, "w", encoding="utf-8") as fh:
            fh.write(
                "import unittest\n\n"
                "class TestSintetico(unittest.TestCase):\n"
                "    def test_aa_ok(self):\n"
                "        self.assertTrue(True)\n\n"
                "    def test_ab_ok(self):\n"
                "        self.assertEqual(1, 1)\n")
        relatorio = os.path.join(self.tmp, "relatorio-clone.json")
        alvo = os.path.join(self.clone, *RUNNER.split("/"))
        p = subprocess.run([sys.executable, alvo, "--suite", suite, "--report", relatorio,
                            "--mode", "regressao"], capture_output=True, text=True)
        self.assertEqual(0, p.returncode, f"stdout={p.stdout!r} stderr={p.stderr!r}")
        self.assertTrue(os.path.isfile(relatorio), "runner não gravou relatório")
        with open(relatorio, encoding="utf-8") as fh:
            doc = json.load(fh)
        with open(os.path.join(self.clone, *RELATORIO_SCHEMA.split("/")), encoding="utf-8") as fh:
            schema = json.load(fh)
        self.assertEqual([], _sch.validar(schema, doc),
                         "relatório emitido no clone não casa o schema do clone")
        # Invariante aritmético: aprovação com contagem incoerente seria relatório mentiroso.
        self.assertEqual(doc["passed"],
                         doc["total"] - doc["failed"] - doc["errors"] - doc["skipped"])
        self.assertEqual(0, doc["failed"])
        self.assertEqual("APROVADO", doc["verdict"])


if __name__ == "__main__":
    unittest.main()
