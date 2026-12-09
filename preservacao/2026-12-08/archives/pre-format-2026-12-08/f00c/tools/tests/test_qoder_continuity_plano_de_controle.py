"""Contrato do plano de controle (MKT-FINAL-00B, Etapa K.5).

O plano de controle é a única fonte de três fatos de estação: `oldAutomationId`,
`newAutomationId` e `legacyLocks`. Esta suíte fixa o contrato desse arquivo — onde é
procurado, qual candidato vence, o que é recusado e o que é aceito — e prova que os testes
configuram explicitamente a própria dependência.

Regras desta suíte:

  * NENHUM teste depende de `QODER_CONTROL_PLANE` presente por acaso no ambiente: `drive()`
    sempre remove a variável do ambiente que passa ao driver, e `P21` prova isso.
  * NENHUM teste usa plano operacional real, atestação real ou identidade local real. Os
    identificadores vêm da fixture versionada `fixtures/control-plane.sintetico.json` ou de
    valores `SINTETICO-*` escritos pelo próprio teste.
  * Todo diretório temporário vive sob `<RAIZ>/.workspace/tmp/`, resolvido pelo checkout
    PRINCIPAL (mesma disciplina da Etapa K.4), nunca dentro da worktree.

Casos que codificam comportamento MEDIDO e não recomendado estão marcados como
`comportamento documentado`: se uma etapa futura endurecer o mecanismo, esses testes têm de
ser revistos conscientemente, e não silenciosamente.
"""
from __future__ import annotations

import importlib.util
import json
import os
import shutil
import subprocess
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SUITE_42 = os.path.join(HERE, "test_qoder_continuity.py")

_spec = importlib.util.spec_from_file_location("ctx_suite_k5", SUITE_42)
CTX = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(CTX)

MAIN = getattr(CTX, "MAIN", None)
TMPBASE = getattr(CTX, "TMPBASE", None)
CANDIDATE = getattr(CTX, "CANDIDATE", None)
VALIDAR_TMPBASE = getattr(CTX, "validar_tmpbase", None)

ENV_VAR = "QODER_CONTROL_PLANE"
NOME_PADRAO = "control-plane.json"
SCHEMA = "qoder-foundation/control-plane@1"
FIXTURE = os.path.join(HERE, "fixtures", "control-plane.sintetico.json")
GIT_URI_A = "https://github.com/sintetico/repo-a.git"
GIT_URI_B = "https://github.com/sintetico/repo-b.git"
COMANDOS_OBRIGATORIOS = ("domain-check", "gate-check", "attest-verify", "attest-write")


def write(path: str, text: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


def plano(antigo, novo, locks=None, schema=SCHEMA, extra=None) -> dict:
    obj = {"schema": schema, "oldAutomationId": antigo, "newAutomationId": novo}
    if locks is not None:
        obj["legacyLocks"] = locks
    if extra:
        obj.update(extra)
    return obj


class Base(unittest.TestCase):
    def setUp(self):
        self.assertIsNotNone(MAIN, "não foi possível resolver o checkout principal")
        self.assertIsNotNone(TMPBASE, "a suíte de 42 casos não expõe TMPBASE")
        self.assertIsNotNone(CANDIDATE, "a suíte de 42 casos não expõe CANDIDATE")
        base = os.path.join(TMPBASE, "plano-de-controle", self.id().rsplit(".", 1)[-1])
        if os.path.isdir(base):
            shutil.rmtree(base)
        os.makedirs(base, exist_ok=True)
        self.base = base
        self.repo_a = self.repo("repo-a", GIT_URI_A)
        self.repo_b = self.repo("repo-b", GIT_URI_B)
        self.state = os.path.join(base, "state")
        os.makedirs(self.state, exist_ok=True)

    def tearDown(self):
        # Mesma disciplina de `worktree` e `contabilidade`: a fixture do caso não sobrevive ao
        # caso. Sem isto, cada execução deixa centenas de diretórios sintéticos sob TMPBASE.
        shutil.rmtree(self.base, ignore_errors=True)

    def repo(self, nome: str, uri: str) -> str:
        repo = os.path.join(self.base, nome)
        write(os.path.join(repo, ".git", "config"),
              '[core]\n\tbare = false\n[remote "origin"]\n\turl = ' + uri + "\n")
        write(os.path.join(repo, "prova.txt"), "conteudo sintetico\n")
        write(os.path.join(repo, "evidencias", "ev.md"), "evidencia sintetica\n")
        return repo

    def state_dir(self, nome: str) -> str:
        st = os.path.join(self.base, nome)
        os.makedirs(st, exist_ok=True)
        return st

    def plan_file(self, nome: str, obj) -> str:
        path = os.path.join(self.base, nome)
        write(path, json.dumps(obj, ensure_ascii=False, indent=2) + "\n")
        return path

    def plan_in_state(self, state: str, obj) -> str:
        path = os.path.join(state, NOME_PADRAO)
        write(path, json.dumps(obj, ensure_ascii=False, indent=2) + "\n")
        return path

    def drive(self, args, state=None, raiz=None, env=None):
        st = state or self.state
        rz = raiz or self.repo_a
        # `--raiz` e `--control-plane` pertencem ao subparser: vêm depois do subcomando.
        cmd = [sys.executable, CANDIDATE, "--root", st] + list(args) + ["--raiz", rz]
        e = dict(os.environ)
        e.pop(ENV_VAR, None)
        e.update(env or {})
        if not (env or {}).get(ENV_VAR):
            self.assertNotIn(ENV_VAR, e,
                             "drive() não pode deixar a variável ambiental vazar para o driver")
        p = subprocess.run(cmd, capture_output=True, text=True, cwd=rz, env=e,
                           timeout=180, encoding="utf-8", errors="replace")
        out = None
        if p.stdout.strip()[:1] in "{[":
            try:
                out = json.loads(p.stdout)
            except json.JSONDecodeError:
                out = None
        return p.returncode, out, p.stdout, p.stderr

    def atestacao(self, state=None):
        path = os.path.join(state or self.state, "CONTROL-PLANE-ATTESTATION.json")
        if not os.path.exists(path):
            return None
        with open(path, encoding="utf-8") as fh:
            return json.load(fh)

    def attest_args(self):
        return ["attest-write", "--supervisor-session-id", "SINTETICO-SUPERVISOR",
                "--workspace-id", "SINTETICO-WORKSPACE", "--evidence-ref", "evidencias/ev.md",
                "--old-automation-revision", "7"]

    def trava(self, repo=None, rel=".workspace/tmp/legado/RUN.lock") -> str:
        path = os.path.join(repo or self.repo_a, rel.replace("/", os.sep))
        write(path, "trava sintetica\n")
        return path


class TestFixtureSintetica(Base):
    def test_P01_fixture_propria_e_bem_formada_e_sem_identidade_real(self):
        self.assertTrue(os.path.exists(FIXTURE), FIXTURE)
        with open(FIXTURE, encoding="utf-8") as fh:
            obj = json.load(fh)
        self.assertIsInstance(obj, dict)
        self.assertEqual(obj.get("schema"), SCHEMA)
        for chave in ("oldAutomationId", "newAutomationId"):
            self.assertIsInstance(obj.get(chave), str)
            self.assertTrue(obj[chave].startswith("SINTETICO-"),
                            f"{chave} precisa ser sintético: {obj[chave]!r}")
        locks = obj.get("legacyLocks")
        self.assertIsInstance(locks, list)
        for item in locks:
            self.assertIsInstance(item, list)
            self.assertEqual(len(item), 2)
            self.assertIsInstance(item[0], str)
            self.assertIsInstance(item[1], str)
        # a fixture é a base de todos os planos desta suíte: o driver tem de aceitá-la
        st = self.state_dir("fixture-aceita")
        shutil.copyfile(FIXTURE, os.path.join(st, NOME_PADRAO))
        rc, out, _, err = self.drive(self.attest_args(), state=st)
        self.assertEqual(rc, 0, (rc, out, err))
        self.assertEqual(out["result"], "WRITTEN", out)
        at = self.atestacao(st)
        self.assertEqual(at["oldAutomationId"], obj["oldAutomationId"])
        self.assertEqual(at["newAutomationId"], obj["newAutomationId"])


class TestAusencia(Base):
    def test_P02_ausencia_recusa_comando_obrigatorio_com_searched_e_hint(self):
        rc, out, _, err = self.drive(["domain-check"])
        self.assertEqual(rc, 2, (rc, out, err))
        self.assertEqual(out["result"], "REFUSED", out)
        self.assertEqual(out["reason"], "plano-de-controle-incompleto", out)
        self.assertEqual(out["problems"], ["identificador-nao-resolvido: old_automation_id"], out)
        searched = out["searched"]
        self.assertEqual(len(searched), 3, out)
        self.assertIsNone(searched[0])
        self.assertIsNone(searched[1])
        self.assertTrue(searched[2].replace("\\", "/").endswith("/" + NOME_PADRAO), out)
        self.assertIn("--control-plane", out["hint"], out)

    def test_P03_ausencia_nao_bloqueia_comando_nao_obrigatorio(self):
        rc, out, _, err = self.drive(["lock-status"])
        self.assertEqual(rc, 0, (rc, out, err))

    def test_P04_todos_os_comandos_obrigatorios_recusam_sem_plano(self):
        for cmd in COMANDOS_OBRIGATORIOS:
            with self.subTest(cmd=cmd):
                st = self.state_dir("sem-plano-" + cmd)
                args = [cmd]
                if cmd == "attest-verify":
                    alvo = os.path.join(st, "CONTROL-PLANE-ATTESTATION.json")
                    write(alvo, "{}\n")
                    args += ["--attestation", alvo]
                if cmd == "attest-write":
                    args = self.attest_args()
                rc, out, _, err = self.drive(args, state=st)
                self.assertEqual(rc, 2, (cmd, rc, out, err))
                self.assertEqual(out["reason"], "plano-de-controle-incompleto", out)
                self.assertTrue(any(p.startswith("identificador-nao-resolvido")
                                    for p in out["problems"]), out)

    def test_P05_estado_e_criado_antes_da_recusa(self):
        """Comportamento documentado: a recusa por plano não impede a criação do diretório."""
        st = os.path.join(self.base, "estado-inexistente")
        self.assertFalse(os.path.isdir(st))
        rc, out, _, err = self.drive(["domain-check"], state=st)
        self.assertEqual(rc, 2, (rc, out, err))
        self.assertTrue(os.path.isdir(st), "o diretório de estado é criado antes da recusa")
        self.assertEqual(sorted(os.listdir(st)), [], "a recusa não pode gravar estado")


class TestPrecedencia(Base):
    def test_P06_flag_vence_env_e_root(self):
        p_flag = self.plan_file("flag.json", plano("SINTETICO-ANTIGO-FLAG", "SINTETICO-NOVO-FLAG", []))
        p_env = self.plan_file("env.json", plano("SINTETICO-ANTIGO-ENV", "SINTETICO-NOVO-ENV", []))
        self.plan_in_state(self.state, plano("SINTETICO-ANTIGO-ROOT", "SINTETICO-NOVO-ROOT", []))
        rc, out, _, err = self.drive(self.attest_args() + ["--control-plane", p_flag],
                                    env={ENV_VAR: p_env})
        self.assertEqual(rc, 0, (rc, out, err))
        at = self.atestacao()
        self.assertEqual(at["oldAutomationId"], "SINTETICO-ANTIGO-FLAG", at)
        self.assertEqual(at["newAutomationId"], "SINTETICO-NOVO-FLAG", at)

    def test_P07_env_vence_root(self):
        p_env = self.plan_file("env.json", plano("SINTETICO-ANTIGO-ENV", "SINTETICO-NOVO-ENV", []))
        self.plan_in_state(self.state, plano("SINTETICO-ANTIGO-ROOT", "SINTETICO-NOVO-ROOT", []))
        rc, out, _, err = self.drive(self.attest_args(), env={ENV_VAR: p_env})
        self.assertEqual(rc, 0, (rc, out, err))
        self.assertEqual(self.atestacao()["oldAutomationId"], "SINTETICO-ANTIGO-ENV")

    def test_P08_root_e_usado_quando_flag_e_env_ausentes(self):
        self.plan_in_state(self.state, plano("SINTETICO-ANTIGO-ROOT", "SINTETICO-NOVO-ROOT", []))
        rc, out, _, err = self.drive(self.attest_args())
        self.assertEqual(rc, 0, (rc, out, err))
        self.assertEqual(self.atestacao()["oldAutomationId"], "SINTETICO-ANTIGO-ROOT")

    def test_P09_cli_explicito_vence_o_plano(self):
        self.plan_in_state(self.state, plano("SINTETICO-ANTIGO-PLANO", "SINTETICO-NOVO-PLANO", []))
        rc, out, _, err = self.drive(self.attest_args() +
                                     ["--old-automation-id", "SINTETICO-ANTIGO-CLI",
                                      "--new-automation-id", "SINTETICO-NOVO-CLI"])
        self.assertEqual(rc, 0, (rc, out, err))
        at = self.atestacao()
        self.assertEqual(at["oldAutomationId"], "SINTETICO-ANTIGO-CLI", at)
        self.assertEqual(at["newAutomationId"], "SINTETICO-NOVO-CLI", at)

    def test_P10_plano_de_outro_diretorio_de_estado_nao_e_encontrado(self):
        outro = self.state_dir("outro-estado")
        self.plan_in_state(outro, plano("SINTETICO-ANTIGO", "SINTETICO-NOVO", []))
        rc, out, _, err = self.drive(["domain-check"], state=self.state)
        self.assertEqual(rc, 2, (rc, out, err))
        self.assertEqual(out["problems"], ["identificador-nao-resolvido: old_automation_id"], out)


class TestCorrupcao(Base):
    def test_P11_corrupcao_na_flag_nao_faz_fallback_para_env_nem_root(self):
        p_flag = os.path.join(self.base, "flag-corrompido.json")
        write(p_flag, "{ isto nao e json\n")
        p_env = self.plan_file("env.json", plano("SINTETICO-ANTIGO-ENV", "SINTETICO-NOVO-ENV", []))
        self.plan_in_state(self.state, plano("SINTETICO-ANTIGO-ROOT", "SINTETICO-NOVO-ROOT", []))
        rc, out, _, err = self.drive(["domain-check", "--control-plane", p_flag],
                                    env={ENV_VAR: p_env})
        self.assertEqual(rc, 2, (rc, out, err))
        self.assertEqual(out["reason"], "plano-de-controle-incompleto", out)
        self.assertEqual(len(out["problems"]), 1, out)
        self.assertTrue(out["problems"][0].startswith("plano-ilegivel:"), out)
        self.assertEqual(len(out["searched"]), 3, out)
        self.assertEqual(os.path.normcase(out["searched"][0]), os.path.normcase(p_flag))

    def test_P12_corrupcao_no_env_nao_faz_fallback_para_root(self):
        p_env = os.path.join(self.base, "env-corrompido.json")
        write(p_env, "{ nao e json\n")
        self.plan_in_state(self.state, plano("SINTETICO-ANTIGO-ROOT", "SINTETICO-NOVO-ROOT", []))
        rc, out, _, err = self.drive(["domain-check"], env={ENV_VAR: p_env})
        self.assertEqual(rc, 2, (rc, out, err))
        self.assertTrue(out["problems"][0].startswith("plano-ilegivel:"), out)
        self.assertEqual(os.path.normcase(out["searched"][1]), os.path.normcase(p_env))

    def test_P13_json_valido_nao_objeto_e_recusado(self):
        write(os.path.join(self.state, NOME_PADRAO), '["lista", "nao", "objeto"]\n')
        rc, out, _, err = self.drive(["domain-check"])
        self.assertEqual(rc, 2, (rc, out, err))
        self.assertTrue(out["problems"][0].startswith("plano-ilegivel:"), out)

    def test_P14_plano_vazio_e_recusado(self):
        write(os.path.join(self.state, NOME_PADRAO), "")
        rc, out, _, err = self.drive(["domain-check"])
        self.assertEqual(rc, 2, (rc, out, err))
        self.assertTrue(out["problems"][0].startswith("plano-ilegivel:"), out)

    def test_P15_caminho_do_plano_sendo_diretorio_e_recusado(self):
        os.makedirs(os.path.join(self.state, NOME_PADRAO), exist_ok=True)
        rc, out, _, err = self.drive(["domain-check"])
        self.assertEqual(rc, 2, (rc, out, err))
        self.assertTrue(out["problems"][0].startswith("plano-ilegivel:"), out)

    def test_P16_identificador_vazio_e_recusado(self):
        self.plan_in_state(self.state, plano("", "SINTETICO-NOVO", []))
        rc, out, _, err = self.drive(["domain-check"])
        self.assertEqual(rc, 2, (rc, out, err))
        self.assertEqual(out["problems"], ["identificador-nao-resolvido: old_automation_id"], out)


class TestLegacyLocks(Base):
    def test_P17_normalizacao_de_pares_dicionarios_e_traversal(self):
        self.trava()
        write(os.path.join(self.repo_a, ".workspace/tmp/legado/outro.lock"), "outra\n")
        write(os.path.join(self.repo_a, ".workspace/tmp/legado/sem-rotulo.lock"), "sem rotulo\n")
        locks = [
            [".workspace/tmp/legado/RUN.lock", "trava do domínio anterior"],
            {"path": ".workspace/tmp/legado/outro.lock", "label": "rotulo do dicionario"},
            {"path": ".workspace/tmp/legado/sem-rotulo.lock"},
            ["../fora/RUN.lock", "referencia com traversal"],
        ]
        self.plan_in_state(self.state, plano("SINTETICO-ANTIGO", "SINTETICO-NOVO", locks))
        rc, out, _, err = self.drive(["domain-check", "--old-job-disabled"])
        self.assertEqual(rc, 2, (rc, out, err))
        self.assertEqual(out["result"], "BLOCKED", out)
        labels = [s.get("label") for s in out["signals"]]
        self.assertIn("trava do domínio anterior", labels, out)
        self.assertIn("rotulo do dicionario", labels, out)
        self.assertIn("trava legada", labels, out)  # rótulo padrão
        self.assertIn("referencia com traversal", labels, out)
        bloqueios = [s for s in out["signals"] if s.get("blocking")]
        self.assertEqual(len(bloqueios), 2, out)

    def test_P18_legacylocks_nao_lista_e_recusado_fail_closed(self):
        """Regra do contrato: plano presente com `legacyLocks` irreconhecível RECUSA.

        Sem esta regra, a mesma trava no disco produz BLOCKED com plano bem formado e CLEAR
        com plano malformado — o `domain-check` deixaria de ver o domínio anterior.
        """
        self.trava()
        self.plan_in_state(self.state,
                           plano("SINTETICO-ANTIGO", "SINTETICO-NOVO",
                                 ".workspace/tmp/legado/RUN.lock"))
        rc, out, _, err = self.drive(["domain-check", "--old-job-disabled"])
        self.assertEqual(rc, 2, (rc, out, err))
        self.assertNotEqual(out.get("result"), "CLEAR", out)
        self.assertEqual(out["result"], "REFUSED", out)
        self.assertEqual(out["reason"], "plano-de-controle-incompleto", out)
        self.assertIn("legacyLocks-deveria-ser-lista", out["problems"], out)

    def test_P19_entrada_invalida_em_legacylocks_e_recusada(self):
        """Nenhuma entrada pode ser descartada em silêncio: o índice vai para `problems`."""
        self.trava()
        locks = [[".workspace/tmp/legado/RUN.lock", "trava válida"],
                 "entrada-invalida-solta"]
        self.plan_in_state(self.state, plano("SINTETICO-ANTIGO", "SINTETICO-NOVO", locks))
        rc, out, _, err = self.drive(["domain-check", "--old-job-disabled"])
        self.assertEqual(rc, 2, (rc, out, err))
        self.assertEqual(out["result"], "REFUSED", out)
        self.assertTrue(any(p.startswith("legacyLocks-entrada-invalida: 1") for p in out["problems"]),
                        out)

    def test_P20_dicionario_sem_path_e_recusado(self):
        self.trava()
        locks = [{"caminho": ".workspace/tmp/legado/RUN.lock"}]
        self.plan_in_state(self.state, plano("SINTETICO-ANTIGO", "SINTETICO-NOVO", locks))
        rc, out, _, err = self.drive(["domain-check", "--old-job-disabled"])
        self.assertEqual(rc, 2, (rc, out, err))
        self.assertEqual(out["result"], "REFUSED", out)
        self.assertTrue(any(p.startswith("legacyLocks-entrada-invalida: 0") for p in out["problems"]),
                        out)

    def test_P21_legacylocks_valido_continua_sendo_aceito(self):
        """A regra fail-closed não pode quebrar o plano bem formado."""
        self.trava()
        self.plan_in_state(self.state,
                           plano("SINTETICO-ANTIGO", "SINTETICO-NOVO",
                                 [[".workspace/tmp/legado/RUN.lock", "trava do domínio anterior"]]))
        rc, out, _, err = self.drive(["domain-check", "--old-job-disabled"])
        self.assertEqual(rc, 2, (rc, out, err))
        self.assertEqual(out["result"], "BLOCKED", out)
        self.assertEqual(out["blockingCount"], 1, out)

    def test_P22_legacylocks_ausente_equivale_a_sem_travas(self):
        self.trava()
        self.plan_in_state(self.state, plano("SINTETICO-ANTIGO", "SINTETICO-NOVO"))
        rc, out, _, err = self.drive(["domain-check", "--old-job-disabled"])
        self.assertEqual(rc, 0, (rc, out, err))
        self.assertEqual(out["result"], "CLEAR", out)
        self.assertEqual(out["signals"], [], out)


class TestIndependenciaDeAmbiente(Base):
    def test_P23_variavel_ambiental_do_processo_nao_vaza_para_o_driver(self):
        p_env = self.plan_file("env.json", plano("SINTETICO-ANTIGO-ENV", "SINTETICO-NOVO-ENV", []))
        anterior = os.environ.get(ENV_VAR)
        os.environ[ENV_VAR] = p_env
        try:
            rc, out, _, err = self.drive(["domain-check"])
        finally:
            if anterior is None:
                os.environ.pop(ENV_VAR, None)
            else:
                os.environ[ENV_VAR] = anterior
        self.assertEqual(rc, 2, (rc, out, err))
        self.assertEqual(out["problems"], ["identificador-nao-resolvido: old_automation_id"], out)
        self.assertIsNone(out["searched"][1], "o ambiente do teste não pode chegar ao driver")

    def test_P24_variavel_ambiental_e_usada_quando_o_teste_a_configura(self):
        p_env = self.plan_file("env.json", plano("SINTETICO-ANTIGO-ENV", "SINTETICO-NOVO-ENV", []))
        rc, out, _, err = self.drive(self.attest_args(), env={ENV_VAR: p_env})
        self.assertEqual(rc, 0, (rc, out, err))
        self.assertEqual(self.atestacao()["oldAutomationId"], "SINTETICO-ANTIGO-ENV")


class TestOutraEstacaoEOutroRepositorio(Base):
    def test_P25_plano_de_outra_estacao_e_aceito_sem_vinculo_de_identidade(self):
        """Comportamento documentado: o plano não tem campo de identidade.

        O driver usa os identificadores que encontrar no diretório de estado e grava a
        atestação com o host DESTE processo. Não existe verificação de que o plano pertence a
        esta estação — a confiança está no diretório de estado, não no conteúdo do plano.
        """
        self.plan_in_state(self.state,
                           plano("SINTETICO-ANTIGO-DA-OUTRA-ESTACAO",
                                 "SINTETICO-NOVO-DA-OUTRA-ESTACAO", []))
        rc, out, _, err = self.drive(self.attest_args())
        self.assertEqual(rc, 0, (rc, out, err))
        at = self.atestacao()
        self.assertEqual(at["oldAutomationId"], "SINTETICO-ANTIGO-DA-OUTRA-ESTACAO", at)
        self.assertEqual(at["stationIdentity"], __import__("socket").gethostname(), at)

    def test_P26_plano_e_aplicado_a_outro_repositorio_sem_recusa(self):
        """Comportamento documentado: o plano é do diretório de estado, não do repositório."""
        self.plan_in_state(self.state,
                           plano("SINTETICO-ANTIGO", "SINTETICO-NOVO",
                                 [[".workspace/tmp/legado/RUN.lock", "trava do domínio anterior"]]))
        rc, out, _, err = self.drive(self.attest_args(), raiz=self.repo_b)
        self.assertEqual(rc, 0, (rc, out, err))
        at = self.atestacao()
        self.assertEqual(at["repositoryIdentity"], "github.com/sintetico/repo-b", at)

    def test_P27_legacylocks_resolve_contra_a_raiz_informada(self):
        """A mesma trava, o mesmo plano, duas raízes: o veredito acompanha a raiz."""
        self.trava(self.repo_a)
        self.plan_in_state(self.state,
                           plano("SINTETICO-ANTIGO", "SINTETICO-NOVO",
                                 [[".workspace/tmp/legado/RUN.lock", "trava do domínio anterior"]]))
        rc_a, out_a, _, err_a = self.drive(["domain-check", "--old-job-disabled"],
                                           raiz=self.repo_a)
        rc_b, out_b, _, err_b = self.drive(["domain-check", "--old-job-disabled"],
                                           raiz=self.repo_b)
        self.assertEqual(rc_a, 2, (rc_a, out_a, err_a))
        self.assertEqual(out_a["result"], "BLOCKED", out_a)
        self.assertEqual(rc_b, 0, (rc_b, out_b, err_b))
        self.assertEqual(out_b["result"], "CLEAR", out_b)


class TestComportamentoDocumentado(Base):
    def test_P28_schema_declarado_nao_e_validado(self):
        """Comportamento documentado, não recomendação: `schema` é lido por ninguém."""
        self.plan_in_state(self.state,
                           plano("SINTETICO-ANTIGO", "SINTETICO-NOVO", [],
                                 schema="qoder-foundation/control-plane@99"))
        rc, out, _, err = self.drive(self.attest_args())
        self.assertEqual(rc, 0, (rc, out, err))
        self.assertEqual(self.atestacao()["oldAutomationId"], "SINTETICO-ANTIGO")

    def test_P29_tipo_do_identificador_nao_e_validado(self):
        """Comportamento documentado, não recomendação: o tipo do identificador passa."""
        write(os.path.join(self.state, NOME_PADRAO),
              json.dumps({"schema": SCHEMA, "oldAutomationId": 12345,
                          "newAutomationId": ["lista"]}, indent=2) + "\n")
        rc, out, _, err = self.drive(self.attest_args())
        self.assertEqual(rc, 0, (rc, out, err))
        at = self.atestacao()
        self.assertEqual(at["oldAutomationId"], 12345, at)
        self.assertEqual(at["newAutomationId"], ["lista"], at)

    def test_P30_campos_desconhecidos_sao_ignorados(self):
        self.plan_in_state(self.state,
                           plano("SINTETICO-ANTIGO", "SINTETICO-NOVO", [],
                                 extra={"campoDesconhecido": {"qualquer": True}}))
        rc, out, _, err = self.drive(self.attest_args())
        self.assertEqual(rc, 0, (rc, out, err))
        self.assertEqual(self.atestacao()["oldAutomationId"], "SINTETICO-ANTIGO")


if __name__ == "__main__":
    unittest.main(verbosity=2)
