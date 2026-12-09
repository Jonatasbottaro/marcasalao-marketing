"""Higiene de fixture: nenhuma suíte deixa diretório de trabalho para trás (MKT-FINAL-00B, K.10).

A Etapa K.8 mediu 347 arquivos órfãos sob `<RAIZ>/.workspace/tmp/qoder-continuity-tests/` e a
K.9 confirmou que o número não cresce (o `setUp` apaga antes de recriar), mas o resíduo continua
existindo depois de uma execução limpa. A causa é estrutural: duas suítes criam fixture e não a
removem.

  * `test_qoder_continuity_confinamento.py` tem `tearDown`, mas ele só remove os links que o caso
    registrou; o diretório base do caso fica.
  * `test_qoder_continuity_plano_de_controle.py` não tem `tearDown` nenhum.

As outras duas suítes que escrevem sob TMPBASE — `worktree` e `contabilidade` — usam
`tempfile.mkdtemp` no `setUp` e `shutil.rmtree(self.tmp, ignore_errors=True)` no `tearDown`. Esta
suíte as inclui como **controles**: provam que a asserção abaixo discrimina (passa onde há
limpeza, falha onde não há) em vez de reprovar qualquer execução.

Regras desta suíte:

  * O caso-alvo precisa terminar com desfecho PASS. Um caso que falha, erro ou skip não prova
    nada sobre o `tearDown` — a asserção de resíduo só é feita depois de conferir o desfecho.
  * Nada aqui escreve fora de TMPBASE nem toca em `tools/tests/` além da própria leitura.
  * Os caminhos esperados são os que as suítes-alvo usam por definição (`TMPBASE/<grupo>/<método>`
    para as nomeadas; entradas novas sob TMPBASE para as de `mkdtemp`), não adivinhação.
"""
from __future__ import annotations

import importlib.util
import os
import shutil
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SUITE_42 = os.path.join(HERE, "test_qoder_continuity.py")

_spec = importlib.util.spec_from_file_location("ctx_suite_k10", SUITE_42)
CTX = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(CTX)

TMPBASE = getattr(CTX, "TMPBASE", None)

CONFINAMENTO = os.path.join(HERE, "test_qoder_continuity_confinamento.py")
PLANO = os.path.join(HERE, "test_qoder_continuity_plano_de_controle.py")
WORKTREE = os.path.join(HERE, "test_qoder_continuity_worktree.py")
CONTABILIDADE = os.path.join(HERE, "test_qoder_continuity_contabilidade.py")


def carregar(nome: str, caminho: str):
    spec = importlib.util.spec_from_file_location(nome, caminho)
    modulo = importlib.util.module_from_spec(spec)
    sys.modules[nome] = modulo
    spec.loader.exec_module(modulo)
    return modulo


def rodar(modulo, classe: str, metodo: str) -> unittest.TestResult:
    """Executa UM caso da suíte-alvo neste processo e devolve o desfecho."""
    res = unittest.TestResult()
    modulo.__dict__[classe](metodo).run(res)
    return res


def desfecho_unico(res: unittest.TestResult, classe: str, metodo: str) -> str:
    if res.errors:
        return f"ERROR: {res.errors[0][1][:300]}"
    if res.failures:
        return f"FAIL: {res.failures[0][1][:300]}"
    if res.skipped:
        return f"SKIP: {res.skipped[0][1][:300]}"
    if res.testsRun != 1:
        return f"testsRun={res.testsRun}"
    return "pass"


def contagem(caminho: str) -> int:
    if not os.path.isdir(caminho):
        return 0
    total = 0
    for _, dirs, files in os.walk(caminho):
        total += len(dirs) + len(files)
    return total


def exigir_pass(res, classe, metodo, rotulo):
    estado = desfecho_unico(res, classe, metodo)
    # Sem isto, "sem resíduo" poderia significar "o caso nem rodou até o tearDown".
    assert estado == "pass", (
        f"{rotulo}: o caso-alvo não terminou em PASS ({estado}); a asserção de resíduo "
        f"seria vazia"
    )


class TestResiduoPorSuíte(unittest.TestCase):
    """Cada suíte que cria fixture sob TMPBASE tem de removê-la no teardown."""

    def test_01_confinamento_nomeado_nao_deixa_residuo(self):
        self.assertIsNotNone(TMPBASE, "a suíte de 42 casos não expõe TMPBASE")
        modulo = carregar("k10_alvo_confinamento", CONFINAMENTO)
        classe, metodo = "TestRelativos", "test_k6_05a_relativo_que_resolve_dentro"
        res = rodar(modulo, classe, metodo)
        exigir_pass(res, classe, metodo, "confinamento")
        base = os.path.join(TMPBASE, "confinamento", metodo)
        self.assertFalse(
            os.path.isdir(base),
            f"confinamento deixou {contagem(base)} itens em {base}: o `tearDown` remove os "
            f"links mas não o diretório do caso",
        )

    def test_02_plano_de_controle_nomeado_nao_deixa_residuo(self):
        self.assertIsNotNone(TMPBASE, "a suíte de 42 casos não expõe TMPBASE")
        modulo = carregar("k10_alvo_plano", PLANO)
        classe, metodo = "TestFixtureSintetica", (
            "test_P01_fixture_propria_e_bem_formada_e_sem_identidade_real")
        res = rodar(modulo, classe, metodo)
        exigir_pass(res, classe, metodo, "plano-de-controle")
        base = os.path.join(TMPBASE, "plano-de-controle", metodo)
        self.assertFalse(
            os.path.isdir(base),
            f"plano-de-controle deixou {contagem(base)} itens em {base}: a suíte não tem "
            f"`tearDown`",
        )

    def test_03_controle_worktree_mkdtemp_nao_deixa_residuo(self):
        self._controle_mkdtemp("k10_alvo_worktree", WORKTREE, "TestResolucaoDaBase",
                               "test_w01_checkout_principal", "k4-")

    def test_04_controle_contabilidade_mkdtemp_nao_deixa_residuo(self):
        self._controle_mkdtemp("k10_alvo_contabilidade", CONTABILIDADE,
                               "TestContabilidadeOperacional", "test_j01_circuito_fechado", "ctb-")

    def test_05_controle_42_casos_mkdtemp_nao_deixa_residuo(self):
        self._controle_mkdtemp("k10_alvo_42", SUITE_42, "TestRaizEConfinamento",
                               "test_ctx01_cwd_diferente", "ctx-")

    def _controle_mkdtemp(self, nome, caminho, classe, metodo, prefixo):
        """As suítes bem-comportadas criam diretório ALEATÓRIO; a firma é a entrada nova."""
        self.assertIsNotNone(TMPBASE, "a suíte de 42 casos não expõe TMPBASE")
        antes = set(os.listdir(TMPBASE))
        modulo = carregar(nome, caminho)
        res = rodar(modulo, classe, metodo)
        exigir_pass(res, classe, metodo, f"controle {prefixo}")
        novos = [e for e in set(os.listdir(TMPBASE)) - antes if e.startswith(prefixo)]
        self.assertEqual(
            novos, [],
            f"controle {prefixo} deixou {len(novos)} diretório(s) novos sob {TMPBASE}",
        )


class TestTeardownHerdado(unittest.TestCase):
    """A limpeza tem de valer para TODAS as classes, não só para o caso amostrado.

    Se uma subclasse redefinir `tearDown` sem chamar o da base, ela volta a vazar e os testes
    acima — que amostram um caso por suíte — não pegam. Esta asserção cobre o resto por estrutura.
    """

    def _conferir(self, nome, caminho):
        modulo = carregar(nome, caminho)
        base_cls = getattr(modulo, "Base", None)
        self.assertIsNotNone(base_cls, f"{caminho}: nenhuma classe `Base` para herdar o teardown")
        vazando = []
        for nome_cls, cls in vars(modulo).items():
            if not isinstance(cls, type) or not issubclass(cls, unittest.TestCase):
                continue
            if cls is base_cls:
                continue
            if cls.tearDown is not base_cls.tearDown:
                vazando.append(nome_cls)
        return vazando

    def test_06_confinamento_nao_redefine_teardown(self):
        self.assertEqual(self._conferir("k10_heranca_confinamento", CONFINAMENTO), [])

    def test_07_plano_de_controle_nao_redefine_teardown(self):
        self.assertEqual(self._conferir("k10_heranca_plano", PLANO), [])


if __name__ == "__main__":
    sys.exit(unittest.main(verbosity=2))
