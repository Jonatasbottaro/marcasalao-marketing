"""Execução segura em worktrees (MKT-FINAL-00B, Etapa K.4).

Problema medido: a suíte de 42 casos resolvia a base de temporários pelo ancestral `.git`
do próprio arquivo. Dentro de uma worktree esse ancestral é um ARQUIVO e a resolução devolve
a própria worktree, de modo que as fixtures nasciam em
`.workspace/worktrees/<x>/.workspace/tmp/...` — exatamente a assinatura que o driver recusa
por `raiz-operacional-duplicada` (Q05-F22). O efeito colateral não era só a recusa: a suíte
materializava a árvore duplicada que a F22 existe para impedir.

O que esta suíte exige, e o que ela NÃO faz:

* exige que a base de temporários das suítes de continuidade resolva no **checkout principal**,
  mesmo quando o arquivo roda dentro de uma worktree;
* exige que a validação F22 continue recusando estado duplicado real — inclusive quando o
  caminho chega por `..` ou por um ponto de junção;
* **não** enfraquece F22: nenhum cenário aqui pede ao driver que aceite a árvore aninhada.

Separação que a Etapa K.4 pede, e onde cada peça mora:

  A  localização do módulo testado .... `CTX.CANDIDATE` (ao lado deste arquivo)
  B  arquivos temporários de teste ... `CTX.TMPBASE` (checkout principal)
  C  raiz operacional legítima ....... `--raiz`/`--root` do driver (checkout principal)
  D  evidências ...................... `CTX.TMPBASE` (checkout principal)

Cenários mínimos (W01..W10): checkout principal, worktree, subdiretório, caminho com
espaços, raiz operacional explícita, diretório temporário inválido, tentativa de
`.workspace` duplicada, junction, symlink, caminho fora da raiz.

Um cenário que a estação não consegue exercitar é registrado como `NAO_COMPROVADO` e o teste
é PULADO — nunca aprovado. Esta suíte não declara testes opcionais, então todo skip é omissão
de teste obrigatório e o runner devolve `INCOMPLETO`.
"""
from __future__ import annotations

import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SUITE_42 = os.path.join(HERE, "test_qoder_continuity.py")
RESULTS: list[dict] = []


def _carregar_suite_42():
    """Importa a suíte de 42 casos só para ler a resolução real dela (A/B/C/D)."""
    spec = importlib.util.spec_from_file_location("ctx_suite_k4", SUITE_42)
    if spec is None or spec.loader is None:
        raise ImportError("não foi possível carregar " + SUITE_42)
    modulo = importlib.util.module_from_spec(spec)
    sys.modules["ctx_suite_k4"] = modulo
    spec.loader.exec_module(modulo)
    return modulo


CTX = _carregar_suite_42()
MAIN = getattr(CTX, "MAIN", None)
TMPBASE = CTX.TMPBASE
CANDIDATE = CTX.CANDIDATE

WORKSPACE_MARKER = ".workspace"
WORKTREE_MARKER = "worktrees"


def assinatura_duplicada(path: str) -> bool:
    """Mesma regra do driver, aplicada aqui só para descrever o cenário esperado."""
    partes = [p.casefold() for p in os.path.normpath(os.path.realpath(path)).replace("\\", "/")
              .split("/") if p not in ("", ".")]
    for i in range(len(partes) - 2):
        if partes[i] == WORKSPACE_MARKER and partes[i + 1] == WORKTREE_MARKER:
            if WORKSPACE_MARKER in partes[i + 2:]:
                return True
    return False


class Base(unittest.TestCase):
    """Checkout principal sintético + worktree sintética, ambos fora do Git real."""

    def setUp(self):
        os.makedirs(TMPBASE, exist_ok=True)
        self.tmp = tempfile.mkdtemp(prefix="k4-", dir=TMPBASE)
        self.raiz = os.path.join(self.tmp, "principal")
        os.makedirs(os.path.join(self.raiz, ".git"), exist_ok=True)
        with open(os.path.join(self.raiz, "prova.txt"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write("conteudo de prova\n")
        self.links: list[str] = []

    def tearDown(self):
        for link in self.links:
            try:
                if os.path.islink(link):
                    os.unlink(link)
                elif os.path.isdir(link):
                    os.rmdir(link)
            except OSError:
                pass
        shutil.rmtree(self.tmp, ignore_errors=True)

    def worktree(self, nome="w1", raiz=None):
        raiz = raiz or self.raiz
        gitdir = os.path.join(raiz, ".git", "worktrees", nome)
        os.makedirs(gitdir, exist_ok=True)
        with open(os.path.join(gitdir, "commondir"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write("../\n")
        wt = os.path.join(raiz, WORKSPACE_MARKER, WORKTREE_MARKER, nome)
        os.makedirs(wt, exist_ok=True)
        with open(os.path.join(wt, ".git"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write("gitdir: " + gitdir.replace("\\", "/") + "\n")
        return wt

    def drive(self, args, root, raiz=None, cwd=None):
        cmd = [sys.executable, CANDIDATE, "--root", root] + list(args)
        if raiz:
            cmd += ["--raiz", raiz]
        e = dict(os.environ)
        e.pop("QODER_CONTROL_PLANE", None)
        p = subprocess.run(cmd, capture_output=True, text=True, cwd=cwd or self.raiz,
                           env=e, timeout=180, encoding="utf-8", errors="replace")
        out = None
        if p.stdout.strip()[:1] in "{[":
            try:
                out = json.loads(p.stdout)
            except json.JSONDecodeError:
                out = None
        return p.returncode, out if out is not None else {
            "raw": p.stdout.strip()[:400], "stderr": p.stderr.strip()[:400]}

    def record(self, cid, cenario, classe, observado, nota=""):
        RESULTS.append({"id": cid, "cenario": cenario, "class": classe,
                        "observado": observado, "nota": nota})
        print(f"[k4] {cid} {cenario} ({classe})")

    def exigir_resolucao(self):
        """Falha de asserção limpa quando a suíte de 42 casos ainda não resolve o principal."""
        resolver = getattr(CTX, "main_checkout_root", None)
        self.assertIsNotNone(
            resolver, "a suíte de 42 casos não expõe main_checkout_root(): a base de "
                      "temporários continua sendo resolvida pelo ancestral .git do próprio "
                      "arquivo, que dentro de uma worktree é a própria worktree")
        return resolver

    def exigir_validador(self):
        validador = getattr(CTX, "validar_tmpbase", None)
        self.assertIsNotNone(
            validador, "a suíte de 42 casos não valida a base de temporários: um TMPBASE "
                       "errado seria usado em silêncio")
        return validador


class TestResolucaoDaBase(Base):
    def test_w01_checkout_principal(self):
        """W01: sem worktree, a base de temporários fica sob o próprio checkout."""
        resolver = self.exigir_resolucao()
        fundo = os.path.join(self.raiz, "tools", "tests")
        os.makedirs(fundo, exist_ok=True)
        self.assertEqual(os.path.realpath(resolver(fundo)), os.path.realpath(self.raiz))
        base = os.path.join(self.raiz, WORKSPACE_MARKER, "tmp", "k4")
        self.assertFalse(assinatura_duplicada(base), base)
        rc, out = self.drive(["lock-acquire", "--session-id", "s1", "--run-id", "r1"],
                             root=base, raiz=self.raiz)
        self.assertEqual((rc, out.get("result")), (0, "ACQUIRED"), out)
        self.record("W01", "checkout principal", "REAL",
                    {"raizResolvida": os.path.realpath(resolver(fundo)),
                     "base": base, "trava": out.get("result")},
                    "resolução devolve o próprio checkout e o driver aceita a base legítima")

    def test_w02_worktree(self):
        """W02: dentro de uma worktree, a base resolve no checkout PRINCIPAL."""
        resolver = self.exigir_resolucao()
        wt = self.worktree()
        fundo = os.path.join(wt, "tools", "tests")
        os.makedirs(fundo, exist_ok=True)
        self.assertEqual(os.path.realpath(resolver(fundo)), os.path.realpath(self.raiz))
        # a base legítima fica no principal; a worktree não ganha .workspace própria
        base = os.path.join(self.raiz, WORKSPACE_MARKER, "tmp", "k4-w2")
        rc, out = self.drive(["lock-acquire", "--session-id", "s1", "--run-id", "r1"],
                             root=base, raiz=self.raiz)
        self.assertEqual((rc, out.get("result")), (0, "ACQUIRED"), out)
        self.assertFalse(os.path.exists(os.path.join(wt, WORKSPACE_MARKER)),
                         "a execução não pode criar .workspace dentro da worktree")
        self.record("W02", "worktree", "REAL",
                    {"raizResolvida": os.path.realpath(resolver(fundo)),
                     "worktree": wt, "aninhadaCriada": os.path.exists(
                         os.path.join(wt, WORKSPACE_MARKER))},
                    "resolver pelo ancestral .git devolveria a worktree; o que se exige é o "
                    "checkout principal, que é onde o estado do driver vive")

    def test_w03_subdiretorio(self):
        """W03: a resolução não depende da profundidade de onde o arquivo é chamado."""
        resolver = self.exigir_resolucao()
        wt = self.worktree()
        profundo_wt = os.path.join(wt, "a", "b", "c", "d")
        profundo_raiz = os.path.join(self.raiz, "x", "y", "z")
        for d in (profundo_wt, profundo_raiz):
            os.makedirs(d, exist_ok=True)
        self.assertEqual(os.path.realpath(resolver(profundo_wt)), os.path.realpath(self.raiz))
        self.assertEqual(os.path.realpath(resolver(profundo_raiz)), os.path.realpath(self.raiz))
        self.record("W03", "subdiretório", "REAL",
                    {"worktreeProfunda": os.path.realpath(resolver(profundo_wt)),
                     "principalProfunda": os.path.realpath(resolver(profundo_raiz))},
                    "ambas as profundidades convergem para o checkout principal")

    def test_w04_caminho_com_espacos(self):
        """W04: espaço e cedilha no caminho do checkout e da worktree."""
        resolver = self.exigir_resolucao()
        raiz = os.path.join(self.tmp, "principal com espaços e ç")
        os.makedirs(os.path.join(raiz, ".git"), exist_ok=True)
        wt = self.worktree(nome="w com espaço", raiz=raiz)
        fundo = os.path.join(wt, "pasta com espaço", "tests")
        os.makedirs(fundo, exist_ok=True)
        self.assertEqual(os.path.realpath(resolver(fundo)), os.path.realpath(raiz))
        base = os.path.join(raiz, WORKSPACE_MARKER, "tmp", "k4 w4")
        rc, out = self.drive(["lock-acquire", "--session-id", "s1", "--run-id", "r1"],
                             root=base, raiz=raiz, cwd=raiz)
        self.assertEqual((rc, out.get("result")), (0, "ACQUIRED"), out)
        self.record("W04", "caminho com espaços", "REAL",
                    {"raizResolvida": os.path.realpath(resolver(fundo)),
                     "trava": out.get("result")},
                    "nada de aspas montadas à mão: subprocess em lista, caminho com espaço e "
                    "caractere não-ASCII")

    def test_w05_raiz_operacional_explicita(self):
        """W05: `--raiz` explícita manda no destino, mesmo com cwd na worktree."""
        resolver = self.exigir_resolucao()
        wt = self.worktree()
        self.assertEqual(os.path.realpath(resolver(wt)), os.path.realpath(self.raiz))
        base = os.path.join(self.raiz, WORKSPACE_MARKER, "logs", "k4-w5")
        rc, out = self.drive(["lock-acquire", "--session-id", "s1", "--run-id", "r1"],
                             root=base, raiz=self.raiz, cwd=wt)
        self.assertEqual((rc, out.get("result")), (0, "ACQUIRED"), out)
        self.assertTrue(os.path.exists(os.path.join(base, "RUN.lock")))
        self.assertFalse(os.path.exists(os.path.join(wt, WORKSPACE_MARKER)))
        self.record("W05", "raiz operacional explícita", "REAL",
                    {"cwd": wt, "raiz": self.raiz, "trava": out.get("result")},
                    "cwd na worktree + `--raiz` explícita: a trava cai no principal")

    def test_w06_diretorio_temporario_invalido(self):
        """W06: base de temporários fora de `<raiz>/.workspace/` é recusada, não usada."""
        validador = self.exigir_validador()
        self.assertTrue(TMPBASE.startswith(os.path.realpath(MAIN) + os.sep), TMPBASE)
        sistema = os.path.join(tempfile.gettempdir(), "k4-nao-pode")
        wt = self.worktree()
        dentro_da_worktree = os.path.join(wt, WORKSPACE_MARKER, "tmp", "k4")
        for rotulo, candidato in (("temp-do-sistema", sistema),
                                  ("worktree-interna", dentro_da_worktree),
                                  ("irma-do-checkout", os.path.join(self.tmp, "irma"))):
            with self.assertRaises(ValueError, msg=rotulo) as ctx:
                validador(candidato, self.raiz)
            self.assertIn(".workspace", str(ctx.exception), rotulo)
        aceito = validador(os.path.join(self.raiz, WORKSPACE_MARKER, "tmp", "k4"), self.raiz)
        self.assertFalse(assinatura_duplicada(aceito), aceito)
        self.record("W06", "diretório temporário inválido", "REAL",
                    {"rejeitados": ["temp-do-sistema", "worktree-interna", "irma-do-checkout"],
                     "aceito": aceito},
                    "`%TEMP%` do sistema e a worktree interna são recusados pela própria "
                    "suíte, antes de qualquer escrita")

    def test_w07_workspace_duplicada(self):
        """W07: F22 continua recusando estado duplicado real — e não materializa nada."""
        wt = self.worktree()
        aninhado = os.path.join(wt, WORKSPACE_MARKER, "state")
        rc, out = self.drive(["lock-acquire", "--session-id", "s1", "--run-id", "r1"],
                             root=aninhado, raiz=self.raiz)
        self.assertEqual((rc, out.get("result")), (2, "REFUSED"), out)
        self.assertEqual(out.get("reason"), "raiz-operacional-duplicada", out)
        self.assertFalse(os.path.exists(os.path.join(wt, WORKSPACE_MARKER)),
                         "a recusa não pode ter criado a árvore aninhada")
        # a mesma assinatura tentando entrar por `..`
        contrabandeado = os.path.join(wt, "x", "..", WORKSPACE_MARKER, "state")
        rc2, out2 = self.drive(["lock-acquire", "--session-id", "s1", "--run-id", "r1"],
                               root=contrabandeado, raiz=self.raiz)
        self.assertEqual((rc2, out2.get("result")), (2, "REFUSED"), out2)
        self.assertFalse(os.path.exists(os.path.normpath(contrabandeado)))
        self.record("W07", "tentativa de .workspace duplicada", "REAL",
                    {"reason": out.get("reason"), "signature": out.get("signature"),
                     "suggestedRoot": out.get("suggestedRoot"),
                     "aninhadaCriada": os.path.exists(os.path.join(wt, WORKSPACE_MARKER))},
                    "F22 preservada: a correção de K.4 é na resolução da base de temporários, "
                    "não na validação do driver")

    def test_w08_junction(self):
        """W08: ponto de junção não é atalho para burlar F22."""
        wt = self.worktree()
        alvo = os.path.join(self.raiz, WORKSPACE_MARKER, "tmp", "k4-junction")
        os.makedirs(os.path.dirname(alvo), exist_ok=True)
        p = subprocess.run(["cmd", "/c", "mklink", "/J", alvo, wt],
                           capture_output=True, text=True, timeout=60,
                           encoding="utf-8", errors="replace")
        if p.returncode != 0 or not os.path.exists(alvo):
            self.record("W08", "junction", "NAO_COMPROVADO",
                        {"criacao": f"mklink rc={p.returncode}: {p.stderr.strip()[:160]}"},
                        "não foi possível criar o ponto de junção nesta estação; não se declara "
                        "rejeição que não foi medida")
            self.skipTest("junção indisponível na estação")
        self.links.append(alvo)
        self.assertEqual(os.path.realpath(alvo), os.path.realpath(wt))
        por_dentro = os.path.join(alvo, WORKSPACE_MARKER, "state")
        rc, out = self.drive(["lock-acquire", "--session-id", "s1", "--run-id", "r1"],
                             root=por_dentro, raiz=self.raiz)
        self.assertEqual((rc, out.get("result")), (2, "REFUSED"), out)
        self.assertEqual(out.get("reason"), "raiz-operacional-duplicada", out)
        self.assertFalse(os.path.exists(os.path.join(wt, WORKSPACE_MARKER)))
        self.record("W08", "junction", "REAL",
                    {"junction": alvo, "resolvePara": os.path.realpath(alvo),
                     "reason": out.get("reason")},
                    "a checagem é no caminho RESOLVIDO: o ponto de junção não esconde a "
                    "assinatura `.workspace/worktrees/<x>/.workspace/`")

    def test_w09_symlink(self):
        """W09: symlink — só é aprovado se a estação conseguir criá-lo."""
        wt = self.worktree()
        alvo = os.path.join(self.raiz, WORKSPACE_MARKER, "tmp", "k4-symlink")
        os.makedirs(os.path.dirname(alvo), exist_ok=True)
        criado = None
        try:
            os.symlink(wt, alvo, target_is_directory=True)
            criado = "os.symlink"
        except OSError as exc:
            criado = f"{type(exc).__name__}: {exc}"
        if not os.path.exists(alvo):
            self.record("W09", "symlink", "NAO_COMPROVADO",
                        {"tentativas": ["os.symlink", criado]},
                        "symlink exige privilégio nesta estação; o cenário fica como lacuna "
                        "medida, não como aprovação. A equivalência com junction é DEDUÇÃO, "
                        "não medição.")
            self.skipTest("symlink indisponível na estação")
        self.links.append(alvo)
        por_dentro = os.path.join(alvo, WORKSPACE_MARKER, "state")
        rc, out = self.drive(["lock-acquire", "--session-id", "s1", "--run-id", "r1"],
                             root=por_dentro, raiz=self.raiz)
        self.assertEqual((rc, out.get("result")), (2, "REFUSED"), out)
        self.assertFalse(os.path.exists(os.path.join(wt, WORKSPACE_MARKER)))
        self.record("W09", "symlink", "REAL",
                    {"criacao": criado, "reason": out.get("reason")}, "")

    def test_w10_caminho_fora_da_raiz(self):
        """W10: base fora da raiz do projeto é recusada pela suíte; o driver não confina."""
        validador = self.exigir_validador()
        fora = os.path.join(self.tmp, "fora-do-projeto", "tmp")
        os.makedirs(fora, exist_ok=True)
        with self.assertRaises(ValueError):
            validador(fora, self.raiz)
        # medição do comportamento real do driver, sem endossá-lo:
        rc, out = self.drive(["lock-acquire", "--session-id", "s1", "--run-id", "r1"],
                             root=fora, raiz=self.raiz)
        self.record("W10", "caminho fora da raiz", "REAL",
                    {"validadoPelaSuite": "rejeitado",
                     "driverRc": rc, "driverResultado": out.get("result"),
                     "driverReason": out.get("reason")},
                    "o driver NÃO confina `--root` fora do projeto: isso é regra de política do "
                    "AGENTS.md, não deste mecanismo. O que K.4 exige é que a SUÍTE nunca escolha "
                    "uma base fora da raiz — e ela não escolhe.")


    def test_w11_concordancia_com_git(self):
        """W11: no ambiente real, a resolução por filesystem concorda com o Git."""
        resolver = self.exigir_resolucao()
        p = subprocess.run(["git", "rev-parse", "--git-common-dir"], cwd=HERE,
                           capture_output=True, text=True, timeout=60)
        if p.returncode != 0 or not p.stdout.strip():
            self.record("W11", "concordância com git", "NAO_COMPROVADO",
                        {"git": f"rc={p.returncode}: {p.stderr.strip()[:160]}"},
                        "Git indisponível nesta estação; a resolução por filesystem fica sem "
                        "contraprova externa, e isso é registrado como lacuna, não como aprovação")
            self.skipTest("git indisponível na estação")
        comum = p.stdout.strip()
        if not os.path.isabs(comum):
            comum = os.path.join(HERE, comum)
        comum = os.path.realpath(comum)
        self.assertEqual(os.path.basename(comum), ".git", comum)
        self.assertEqual(os.path.realpath(resolver(HERE)), os.path.dirname(comum))
        self.assertEqual(os.path.realpath(MAIN), os.path.dirname(comum))
        self.record("W11", "concordância com git", "REAL",
                    {"gitCommonDir": comum, "resolvido": os.path.realpath(resolver(HERE)),
                     "baseDeTemporarios": TMPBASE},
                    "o resolver é filesystem puro para funcionar em fixture sintética; esta é a "
                    "contraprova de que ele acerta no ambiente real")


if __name__ == "__main__":
    unittest.main(verbosity=2)
