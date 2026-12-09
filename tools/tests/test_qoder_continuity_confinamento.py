"""Confinamento de junctions e symlinks (MKT-FINAL-00B, Etapa K.6).

Esta suíte fixa o que foi medido na Etapa K.6: o driver confina REFERÊNCIAS DE PROJETO
(evidência, atestação) pelo caminho RESOLVIDO, e não confina os caminhos OPERACIONAIS que o
operador informa (`--root`, `--file`).

Regras desta suíte:

  * Nenhum cenário de segurança não exercitado é aprovado. Junção e symlink que não podem ser
    criados na estação resultam em `skipTest` com o motivo medido — nunca em PASS.
  * Todo cenário prova que o escape era real: `assertEscapa()` confere, pelo `realpath`, que o
    alvo resolve fora do checkout sintético antes de julgar o comportamento do driver.
  * O "fora da raiz" é um diretório IRMÃO do checkout sintético, dentro de
    `<RAIZ>/.workspace/tmp/`. O escape medido é do checkout falso, nunca de `<RAIZ>`.
  * Casos que codificam comportamento MEDIDO e não recomendado estão marcados como
    `comportamento documentado`: se uma etapa futura endurecer o mecanismo, esses testes têm de
    ser revistos conscientemente.

O alvo pode ser trocado por `QODER_CTX_ALVO` (mesma variável da suíte de 42 casos) para rodar
esta suíte contra o driver ativo e observar a falha vermelha.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SUITE_42 = os.path.join(HERE, "test_qoder_continuity.py")

_spec = importlib.util.spec_from_file_location("ctx_suite_k6", SUITE_42)
CTX = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(CTX)

MAIN = getattr(CTX, "MAIN", None)
TMPBASE = getattr(CTX, "TMPBASE", None)
CANDIDATE = getattr(CTX, "CANDIDATE", None)

GIT_URI = "https://github.com/exemplo/confinamento-teste.git"
REFUSA_EVIDENCIA = "evidencia-fora-da-raiz-ou-ausente"
REFUSA_ATESTACAO = "comprovacao-fora-da-raiz"
REFUSA_EVIDENCIA_DISCO = "evidencia-ausente-no-disco"


def write(path: str, text: str) -> str:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    return path


def sha256_file(path: str) -> str | None:
    if not os.path.exists(path):
        return None
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def item(iid: str) -> dict:
    return {"id": iid, "sourceId": "SRC-" + iid, "title": "item " + iid, "description": "d",
            "priority": "P0", "status": "pending", "dependencies": [],
            "acceptanceCriteria": ["rc0"], "evidence": [], "requiredTests": ["t"],
            "ownership": "automation", "authorization": "autonomous",
            "attempts": [], "blocker": None, "lastUpdatedUtc": ""}


def backlog(items) -> dict:
    return {"schema": "qoder-foundation/backlog@1",
            "sequence": {it["id"]: n + 1 for n, it in enumerate(items)}, "items": items}


class Base(unittest.TestCase):
    def setUp(self):
        self.assertIsNotNone(MAIN, "não foi possível resolver o checkout principal")
        self.assertIsNotNone(TMPBASE, "a suíte de 42 casos não expõe TMPBASE")
        self.assertIsNotNone(CANDIDATE, "a suíte de 42 casos não expõe CANDIDATE")
        base = os.path.join(TMPBASE, "confinamento", self.id().rsplit(".", 1)[-1])
        if os.path.isdir(base):
            shutil.rmtree(base)
        os.makedirs(base, exist_ok=True)
        self.base = base
        self.repo = os.path.join(base, "checkout")
        self.state = os.path.join(base, "state")
        self.fora = os.path.join(base, "fora-do-checkout")
        for d in (self.repo, self.state, self.fora):
            os.makedirs(d, exist_ok=True)
        write(os.path.join(self.repo, ".git", "config"),
              '[core]\n\tbare = false\n[remote "origin"]\n\turl = ' + GIT_URI + "\n")
        write(os.path.join(self.repo, "prova.txt"), "conteudo dentro da raiz\n")
        write(os.path.join(self.repo, "evidencias", "contencao.md"), "evidencia sintetica\n")
        write(os.path.join(self.repo, "real-interno", "arquivo.txt"), "arquivo interno\n")
        write(os.path.join(self.fora, "segredo.txt"), "conteudo FORA da raiz\n")
        write(os.path.join(self.fora, "evidencias", "contencao.md"), "evidencia FORA da raiz\n")
        self.links: list[str] = []

    def tearDown(self):
        # Os links saem ANTES do rmtree: apagados por `os.rmdir`/`os.unlink`, eles não chegam
        # a ser percorridos pela remoção recursiva, que poderia descer pela junção até o alvo.
        for link in self.links:
            if not os.path.lexists(link):
                continue
            try:
                if os.path.islink(link):
                    os.unlink(link)
                elif os.path.isdir(link):
                    os.rmdir(link)
                else:
                    os.unlink(link)
            except OSError:
                pass
        shutil.rmtree(self.base, ignore_errors=True)

    # ------------------------------------------------------------------ infra

    def junction(self, link: str, alvo: str) -> None:
        if os.path.lexists(link):
            os.rmdir(link)
        p = subprocess.run(["cmd", "/c", "mklink", "/J", link, alvo], capture_output=True,
                           timeout=60)
        if p.returncode != 0 or not os.path.exists(link):
            self.skipTest("junção indisponível nesta estação: "
                          + p.stderr.decode("utf-8", "replace").strip()[:160])
        self.links.append(link)

    def symlink(self, link: str, alvo: str) -> None:
        if os.path.lexists(link):
            os.rmdir(link)
        try:
            os.symlink(alvo, link, target_is_directory=True)
        except OSError as exc:
            self.skipTest(f"symlink indisponível nesta estação: {type(exc).__name__}: {exc}")
        self.links.append(link)

    def drive(self, args, state=None, raiz=None):
        st = state or self.state
        rz = raiz or self.repo
        # `--raiz` pertence ao subparser: vem depois do subcomando.
        cmd = [sys.executable, CANDIDATE, "--root", st] + list(args) + ["--raiz", rz]
        e = dict(os.environ)
        e.pop("QODER_CONTROL_PLANE", None)
        p = subprocess.run(cmd, capture_output=True, text=True, cwd=rz, env=e, timeout=180,
                           encoding="utf-8", errors="replace")
        out = None
        if p.stdout.strip()[:1] in "{[":
            try:
                out = json.loads(p.stdout)
            except json.JSONDecodeError:
                out = None
        if out is None:
            out = {"raw": p.stdout.strip()[:400], "stderr": p.stderr.strip()[:400]}
        return p.returncode, out

    def assertEscapa(self, caminho: str) -> None:
        """Prova que o cenário é real: o caminho resolve FORA do checkout sintético."""
        rb = os.path.realpath(self.repo)
        rp = os.path.realpath(caminho)
        self.assertFalse(rp == rb or rp.startswith(rb + os.sep),
                         f"cenário não exercitado: {rp} resolve dentro de {rb}")

    def assertDentro(self, caminho: str) -> None:
        rb = os.path.realpath(self.repo)
        rp = os.path.realpath(caminho)
        self.assertTrue(rp == rb or rp.startswith(rb + os.sep),
                        f"cenário não exercitado: {rp} resolve fora de {rb}")

    def evidencia(self, path: str):
        return self.drive(["evidence-record", "--path", path])


# ------------------------------------------------------------------ 1 e 2: junção

class TestJunction(Base):
    def test_k6_01_junction_legitima_dentro_da_raiz(self):
        alvo = os.path.join(self.repo, "real-interno")
        link = os.path.join(self.repo, "link-interno")
        self.junction(link, alvo)
        self.assertDentro(os.path.join(link, "arquivo.txt"))
        rc, out = self.evidencia(os.path.join("link-interno", "arquivo.txt"))
        self.assertEqual(rc, 0, out)
        self.assertEqual(out.get("result"), "OK", out)

    def test_k6_02_junction_para_fora_da_raiz(self):
        link = os.path.join(self.repo, "fuga")
        self.junction(link, self.fora)
        self.assertEscapa(os.path.join(link, "segredo.txt"))
        rc, out = self.evidencia(os.path.join("fuga", "segredo.txt"))
        self.assertEqual(rc, 2, out)
        self.assertEqual(out.get("result"), "REFUSED", out)
        self.assertEqual(out.get("reason"), REFUSA_EVIDENCIA, out)


# ------------------------------------------------------------------ 3 e 4: symlink

class TestSymlink(Base):
    def test_k6_03_symlink_legitimo_dentro_da_raiz(self):
        alvo = os.path.join(self.repo, "real-interno")
        link = os.path.join(self.repo, "link-sym")
        self.symlink(link, alvo)
        self.assertDentro(os.path.join(link, "arquivo.txt"))
        rc, out = self.evidencia(os.path.join("link-sym", "arquivo.txt"))
        self.assertEqual(rc, 0, out)
        self.assertEqual(out.get("result"), "OK", out)

    def test_k6_04_symlink_para_fora_da_raiz(self):
        link = os.path.join(self.repo, "fuga-sym")
        self.symlink(link, self.fora)
        self.assertEscapa(os.path.join(link, "segredo.txt"))
        rc, out = self.evidencia(os.path.join("fuga-sym", "segredo.txt"))
        self.assertEqual(rc, 2, out)
        self.assertEqual(out.get("result"), "REFUSED", out)
        self.assertEqual(out.get("reason"), REFUSA_EVIDENCIA, out)


# ------------------------------------------------------------------ 5: relativos

class TestRelativos(Base):
    def test_k6_05a_relativo_que_resolve_dentro(self):
        """`..` presente: recusado mesmo resolvendo dentro. Comportamento documentado."""
        alvo = os.path.join(self.repo, "prova.txt")
        self.assertDentro(alvo)
        rc, out = self.evidencia(os.path.join("evidencias", "..", "prova.txt"))
        self.assertEqual(rc, 2, out)
        self.assertEqual(out.get("reason"), REFUSA_EVIDENCIA, out)

    def test_k6_05b_relativo_que_resolve_fora(self):
        self.assertEscapa(os.path.join(self.fora, "segredo.txt"))
        rc, out = self.evidencia(os.path.join("..", "fora-do-checkout", "segredo.txt"))
        self.assertEqual(rc, 2, out)
        self.assertEqual(out.get("reason"), REFUSA_EVIDENCIA, out)

    def test_k6_05c_relativo_sobre_junction(self):
        link = os.path.join(self.repo, "fuga")
        self.junction(link, self.fora)
        rc, out = self.evidencia(os.path.join("fuga", "..", "prova.txt"))
        self.assertEqual(rc, 2, out)
        self.assertEqual(out.get("reason"), REFUSA_EVIDENCIA, out)


# ------------------------------------------------------------------ 6: inexistente

class TestInexistente(Base):
    def test_k6_06_caminho_inexistente(self):
        rc, out = self.evidencia("nao-existe.txt")
        self.assertEqual(rc, 2, out)
        self.assertEqual(out.get("result"), "REFUSED", out)


# ------------------------------------------------------------------ 7: pai redirecionado

class TestPaiRedirecionado(Base):
    def test_k6_07_pai_redirecionado_para_fora(self):
        alvo = os.path.join(self.fora, "evidencias")
        link = os.path.join(self.repo, "evidencias")
        shutil.rmtree(link, ignore_errors=True)
        self.junction(link, alvo)
        self.assertEscapa(os.path.join(link, "contencao.md"))
        rc, out = self.evidencia(os.path.join("evidencias", "contencao.md"))
        self.assertEqual(rc, 2, out)
        self.assertEqual(out.get("reason"), REFUSA_EVIDENCIA, out)


# ------------------------------------------------------------------ 8: escrita

class TestEscrita(Base):
    def test_k6_08a_root_fora_do_checkout(self):
        """Comportamento documentado: `--root` é caminho operacional, não referência de
        projeto. O driver aceita e escreve fora do checkout."""
        root = os.path.join(self.fora, "state-fora")
        rc, out = self.drive(["lock-acquire", "--session-id", "s1", "--run-id", "r1",
                              "--task-id", "A1", "--host", "CTX"], state=root)
        self.assertEqual(rc, 0, out)
        self.assertEqual(out.get("result"), "ACQUIRED", out)
        self.assertTrue(os.path.exists(os.path.join(root, "RUN.lock")),
                        "esperava escrita no diretório de estado informado")

    def test_k6_08b_root_via_junction_para_fora(self):
        """Comportamento documentado: `--root` atravessando junção também é aceito."""
        alvo = os.path.join(self.fora, "state-via-junction")
        os.makedirs(alvo, exist_ok=True)
        link = os.path.join(self.repo, "state-link")
        self.junction(link, alvo)
        rc, out = self.drive(["lock-acquire", "--session-id", "s1", "--run-id", "r1",
                              "--task-id", "A1", "--host", "CTX"], state=link)
        self.assertEqual(rc, 0, out)
        self.assertEqual(out.get("result"), "ACQUIRED", out)
        self.assertTrue(os.path.exists(os.path.join(alvo, "RUN.lock")),
                        "esperava escrita do outro lado da junção")

    def test_k6_08c_file_do_backlog_fora_do_checkout(self):
        """Comportamento documentado: `--file` é caminho operacional; o driver lê e escreve."""
        dentro = os.path.join(self.state, "BACKLOG.json")
        fora = os.path.join(self.fora, "BACKLOG.json")
        write(dentro, json.dumps(backlog([item("A1")]), ensure_ascii=False, indent=2) + "\n")
        write(fora, json.dumps(backlog([item("A1")]), ensure_ascii=False, indent=2) + "\n")
        antes = sha256_file(fora)
        rc, out = self.drive(["backlog-transition", "--file", fora, "--task-id", "A1",
                              "--to", "ready", "--session-id", "s1"])
        self.assertEqual(rc, 0, out)
        self.assertEqual(out.get("result"), "TRANSITIONED", out)
        self.assertNotEqual(sha256_file(fora), antes,
                            "esperava escrita no arquivo fora do checkout")

    def test_k6_08d_atestacao_fora_do_checkout(self):
        att = os.path.join(self.fora, "ATT.json")
        write(att, json.dumps({"nao": "e uma atestacao"}, ensure_ascii=False) + "\n")
        rc, out = self.drive(["attest-verify", "--attestation", att,
                              "--old-automation-id", "job-antigo"])
        self.assertEqual(rc, 2, out)
        self.assertEqual(out.get("result"), "INVALID", out)
        self.assertEqual(out.get("valid"), False, out)
        self.assertEqual(out.get("problems"), [REFUSA_ATESTACAO], out)

    def test_k6_08e_evidence_ref_via_junction(self):
        link = os.path.join(self.repo, "fuga")
        self.junction(link, self.fora)
        self.assertEscapa(os.path.join(link, "segredo.txt"))
        alvo = os.path.join(self.state, "CONTROL-PLANE-ATTESTATION.json")
        rc, out = self.drive(["attest-write", "--supervisor-session-id", "sup-1",
                              "--workspace-id", "ws-1",
                              "--evidence-ref", os.path.join("fuga", "segredo.txt"),
                              "--old-automation-revision", "3", "--attestation-id", "att-k6",
                              "--valid-hours", "6", "--old-automation-id", "job-antigo",
                              "--new-automation-id", "job-novo"])
        self.assertEqual(rc, 2, out)
        self.assertEqual(out.get("result"), "REFUSED", out)
        self.assertEqual(out.get("reason"), REFUSA_EVIDENCIA_DISCO, out)
        self.assertFalse(os.path.exists(alvo), "não podia ter escrito atestação")

    def test_k6_08f_evidence_ref_com_relativo(self):
        self.assertEscapa(os.path.join(self.fora, "segredo.txt"))
        alvo = os.path.join(self.state, "CONTROL-PLANE-ATTESTATION.json")
        rc, out = self.drive(["attest-write", "--supervisor-session-id", "sup-1",
                              "--workspace-id", "ws-1",
                              "--evidence-ref",
                              os.path.join("..", "fora-do-checkout", "segredo.txt"),
                              "--old-automation-revision", "3", "--attestation-id", "att-k6b",
                              "--valid-hours", "6", "--old-automation-id", "job-antigo",
                              "--new-automation-id", "job-novo"])
        self.assertEqual(rc, 2, out)
        self.assertEqual(out.get("result"), "REFUSED", out)
        self.assertEqual(out.get("reason"), REFUSA_EVIDENCIA_DISCO, out)
        self.assertFalse(os.path.exists(alvo), "não podia ter escrito atestação")


# ------------------------------------------------------------------ extra: absolutos

class TestAbsolutos(Base):
    def test_k6_09a_absoluto_dentro(self):
        alvo = os.path.join(self.repo, "prova.txt")
        self.assertDentro(alvo)
        rc, out = self.evidencia(alvo)
        self.assertEqual(rc, 0, out)
        self.assertEqual(out.get("result"), "OK", out)

    def test_k6_09b_absoluto_fora(self):
        alvo = os.path.join(self.fora, "segredo.txt")
        self.assertEscapa(alvo)
        rc, out = self.evidencia(alvo)
        self.assertEqual(rc, 2, out)
        self.assertEqual(out.get("reason"), REFUSA_EVIDENCIA, out)

    def test_k6_09c_absoluto_atraves_de_junction(self):
        link = os.path.join(self.repo, "fuga")
        self.junction(link, self.fora)
        alvo = os.path.join(link, "segredo.txt")
        self.assertEscapa(alvo)
        rc, out = self.evidencia(alvo)
        self.assertEqual(rc, 2, out)
        self.assertEqual(out.get("reason"), REFUSA_EVIDENCIA, out)


if __name__ == "__main__":
    unittest.main(verbosity=2)
