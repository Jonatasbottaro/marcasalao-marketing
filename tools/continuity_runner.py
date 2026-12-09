"""Runner oficial das suítes de continuidade.

Por que existe: a suíte de 42 casos era executada com `python <arquivo>`, e esse modo devolvia
`EXIT=0` mesmo com 26 falhas medidas, porque o bloco `__main__` não chamava `sys.exit`. Um
relatório que diz "OK" e um processo que sai com 0 não podem coexistir: quem automatiza lê o
código de saída, não o texto.

Este runner é o ponto de entrada canônico. Ele:

* executa a suíte com `unittest` e **deriva o veredito do resultado do `unittest`**, nunca da
  autodeclaração da suíte (`RESULTS[].verdict` é sempre "PASS" por construção e por isso não é
  usado como sinal de aprovação);
* registra `total`, `passed`, `failed`, `errors`, `skipped`, `requiredSkipped`, `optionalSkipped`,
  `requiredMissing`, `simulated`, `unproven`, `exitCode` e `verdict`;
* **não conta SKIP como PASS**: `passed = total - failed - errors - skipped`;
* devolve código de saída coerente com o veredito;
* grava o relatório sem deixar a gravação alterar o código de saída da suíte;
* relê o relatório gravado e, se ele divergir do veredito calculado, sai com
  `INCONSISTENTE` em vez de deixar um relatório mentiroso no disco.

Códigos de saída:

    0  APROVADO               todos os obrigatórios passaram, sem falha, erro ou skip obrigatório
    1  REPROVADO              houve falha de assertion ou erro não tratado
    2  INCOMPLETO             teste obrigatório omitido ou pulado
    3  CONFIGURACAO_AUSENTE   falta insumo obrigatório (suíte, base de comparação)
    4  INTERROMPIDO           a execução foi interrompida antes do fim
    5  INCONSISTENTE          o relatório gravado contradiz o veredito calculado

O relatório é sempre impresso em JSON na última linha do stdout, inclusive nos casos de erro,
para que o chamador possa conferir o veredito sem depender do arquivo.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib
import importlib.util
import io
import json
import os
import sys
import time
import unittest
from datetime import datetime, timezone

SCHEMA = "qoder-continuity/runner-report@1"

EXIT_APROVADO = 0
EXIT_REPROVADO = 1
EXIT_INCOMPLETO = 2
EXIT_CONFIGURACAO = 3
EXIT_INTERROMPIDO = 4
EXIT_INCONSISTENTE = 5

VERDICT_APROVADO = "APROVADO"
VERDICT_REPROVADO = "REPROVADO"
VERDICT_INCOMPLETO = "INCOMPLETO"
VERDICT_CONFIGURACAO_AUSENTE = "CONFIGURACAO_AUSENTE"
VERDICT_INTERROMPIDO = "INTERROMPIDO"
VERDICT_INCONSISTENTE = "INCONSISTENTE"
VERDICT_DIAGNOSTICO = "DIAGNOSTICO"

MODOS = ("regressao", "comparativa", "homologacao", "diagnostico")
MODOS_COM_BASE = ("comparativa", "homologacao")


def utc() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z"


def sha256_file(path: str) -> str | None:
    try:
        with open(path, "rb") as fh:
            return hashlib.sha256(fh.read()).hexdigest()
    except OSError:
        return None


def _escrever_json(caminho: str, obj: dict) -> None:
    """Escrita do relatório. Separada para permitir teste de sabotagem do próprio runner."""
    diretorio = os.path.dirname(os.path.abspath(caminho))
    if diretorio:
        os.makedirs(diretorio, exist_ok=True)
    with open(caminho, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(json.dumps(obj, ensure_ascii=False, indent=2) + "\n")


def write_report(caminho: str, manifesto: dict) -> None:
    _escrever_json(caminho, manifesto)


class _Gravador(unittest.TestResult):
    """Registra o desfecho real de cada teste; é a única fonte de verdade do veredito."""

    def __init__(self, *args, **kwargs):
        # O TextTestRunner instancia o resultclass com (stream, descriptions, verbosity, durations);
        # o TestResult não usa nenhum deles, então a assinatura é absorvida aqui.
        super().__init__()
        self.casos: list[dict] = []
        self._atual: dict | None = None

    def startTest(self, test):
        super().startTest(test)
        nome = getattr(test, "_testMethodName", None) or str(test)
        self._atual = {"test": nome, "outcome": "pass", "detalhe": None}
        self.casos.append(self._atual)

    def _marcar(self, outcome: str, detalhe) -> None:
        if self._atual is not None:
            self._atual["outcome"] = outcome
            self._atual["detalhe"] = detalhe

    def addSuccess(self, test):
        super().addSuccess(test)

    def addFailure(self, test, err):
        super().addFailure(test, err)
        self._marcar("fail", _texto_erro(err))

    def addError(self, test, err):
        super().addError(test, err)
        self._marcar("error", _texto_erro(err))

    def addSkip(self, test, reason):
        super().addSkip(test, reason)
        self._marcar("skip", reason)


def _texto_erro(err) -> str:
    try:
        tipo, valor, _ = err
        return f"{tipo.__name__}: {valor}"[:2000]
    except Exception:  # noqa: BLE001 — o detalhe é informativo, nunca decide o veredito
        return str(err)[:2000]


def _carregar_modulo(caminho: str, nome: str):
    spec = importlib.util.spec_from_file_location(nome, caminho)
    if spec is None or spec.loader is None:
        raise ImportError(f"não foi possível carregar {caminho}")
    modulo = importlib.util.module_from_spec(spec)
    sys.modules[nome] = modulo
    spec.loader.exec_module(modulo)
    return modulo


def _ids_dos_testes(suite) -> set[str]:
    nomes: set[str] = set()

    def andar(s):
        for item in s:
            if isinstance(item, unittest.TestSuite):
                andar(item)
            else:
                nome = getattr(item, "_testMethodName", None)
                if nome:
                    nomes.add(nome)

    andar(suite)
    return nomes


def _base_vazia() -> dict:
    return {
        "schema": SCHEMA,
        "suite": None,
        "mode": None,
        "target": None,
        "baseline": None,
        "startedUtc": None,
        "finishedUtc": None,
        "durationS": None,
        "total": 0,
        "passed": 0,
        "failed": 0,
        "errors": 0,
        "skipped": 0,
        "requiredSkipped": 0,
        "optionalSkipped": 0,
        "requiredMissing": [],
        "simulated": 0,
        "unproven": 0,
        "cases": [],
        "skips": [],
        "ressalvas": [],
        "reportError": None,
        "configError": None,
        "inconsistencia": None,
        "exitCode": EXIT_APROVADO,
        "verdict": VERDICT_APROVADO,
    }


def _veredito(m: dict, interrompido: bool) -> tuple[int, str]:
    if interrompido:
        return EXIT_INTERROMPIDO, VERDICT_INTERROMPIDO
    if m["configError"]:
        return EXIT_CONFIGURACAO, VERDICT_CONFIGURACAO_AUSENTE
    if m["failed"] or m["errors"]:
        return EXIT_REPROVADO, VERDICT_REPROVADO
    if m["requiredSkipped"] or m["requiredMissing"]:
        return EXIT_INCOMPLETO, VERDICT_INCOMPLETO
    # Diagnóstico parcial nunca é aprovação: o exit 0 diz que nada falhou, o veredito diz que
    # isto não homologa nada.
    if m.get("mode") == "diagnostico":
        return EXIT_APROVADO, VERDICT_DIAGNOSTICO
    return EXIT_APROVADO, VERDICT_APROVADO


def run_suite(suite_path: str | None, *, report_path: str | None = None,
              required_path: str | None = None, mode: str = "regressao",
              baseline_path: str | None = None, target_path: str | None = None) -> dict:
    m = _base_vazia()
    m["mode"] = mode
    inicio = time.time()
    m["startedUtc"] = utc()

    if mode not in MODOS:
        m["configError"] = f"modo desconhecido: {mode}"
    elif not suite_path:
        m["configError"] = "suíte não informada (--suite)"
    elif not os.path.isfile(suite_path):
        m["configError"] = f"suíte inexistente: {suite_path}"
    elif mode in MODOS_COM_BASE and not baseline_path:
        m["configError"] = (
            f"modo {mode} exige linha de base explícita (--baseline); "
            "sem ela a equivalência não pode ser comprovada e a aprovação integral fica bloqueada")
    elif mode in MODOS_COM_BASE and baseline_path and not os.path.isfile(baseline_path):
        m["configError"] = f"linha de base inexistente: {baseline_path}"
    elif mode in MODOS_COM_BASE and not target_path:
        m["configError"] = (
            f"modo {mode} exige alvo explícito (--target); sem ele não há o que comparar "
            "com a linha de base e a aprovação integral fica bloqueada")
    elif mode in MODOS_COM_BASE and target_path and not os.path.isfile(target_path):
        m["configError"] = f"alvo inexistente: {target_path}"
    elif mode in MODOS_COM_BASE and os.path.realpath(baseline_path) == os.path.realpath(target_path):
        m["configError"] = (
            "linha de base e alvo são o mesmo arquivo; comparar um módulo com ele mesmo "
            "não comprova migração")
    elif mode in MODOS_COM_BASE and sha256_file(baseline_path) == sha256_file(target_path):
        m["configError"] = (
            "linha de base e alvo têm o mesmo conteúdo; comparar dois arquivos idênticos "
            "não comprova migração")

    if m["configError"]:
        m["finishedUtc"] = utc()
        m["durationS"] = round(time.time() - inicio, 3)
        m["exitCode"], m["verdict"] = _veredito(m, False)
        _finalizar(m, report_path)
        return m

    m["suite"] = {"path": os.path.abspath(suite_path), "sha256": sha256_file(suite_path)}
    if target_path:
        m["target"] = {"path": os.path.abspath(target_path), "sha256": sha256_file(target_path)}
    if baseline_path:
        m["baseline"] = {"path": os.path.abspath(baseline_path),
                         "sha256": sha256_file(baseline_path)}

    obrigatorios: list[str] = []
    if required_path:
        try:
            with open(required_path, encoding="utf-8") as fh:
                dados = json.load(fh)
            obrigatorios = list(dados.get("required") or [])
        except (OSError, json.JSONDecodeError, AttributeError) as exc:
            m["configError"] = f"lista de obrigatórios inválida ({required_path}): {exc}"

    if m["configError"]:
        m["finishedUtc"] = utc()
        m["durationS"] = round(time.time() - inicio, 3)
        m["exitCode"], m["verdict"] = _veredito(m, False)
        _finalizar(m, report_path)
        return m

    nome_modulo = "suite_sob_teste_" + hashlib.sha256(
        os.path.abspath(suite_path).encode("utf-8")).hexdigest()[:12]
    modulo = _carregar_modulo(suite_path, nome_modulo)
    opcionais = dict(getattr(modulo, "OPTIONAL_TESTS", {}) or {})

    suite = unittest.defaultTestLoader.loadTestsFromModule(modulo)
    descobertos = _ids_dos_testes(suite)
    m["requiredMissing"] = sorted(set(obrigatorios) - descobertos)

    # O TextTestRunner instancia o resultclass internamente; a fábrica guarda a instância criada
    # para que a contagem venha do resultado real e não de um objeto descartado.
    criado: list[_Gravador] = []

    def _fabrica(*args, **kwargs):
        r = _Gravador(*args, **kwargs)
        criado.append(r)
        return r

    buffer = io.StringIO()
    interrompido = False
    try:
        unittest.TextTestRunner(stream=buffer, verbosity=1,
                                resultclass=_fabrica).run(suite)
    except KeyboardInterrupt:
        interrompido = True

    gravador = criado[0] if criado else _Gravador()

    m["total"] = gravador.testsRun
    m["failed"] = len(gravador.failures)
    m["errors"] = len(gravador.errors)
    m["skipped"] = len(gravador.skipped)
    m["passed"] = max(0, m["total"] - m["failed"] - m["errors"] - m["skipped"])
    m["cases"] = gravador.casos

    for teste, motivo in gravador.skipped:
        nome = getattr(teste, "_testMethodName", None) or str(teste)
        opcional = nome in opcionais
        m["skips"].append({"test": nome, "reason": motivo, "obrigatorio": not opcional,
                           "justificativa": opcionais.get(nome)})
        if opcional:
            m["optionalSkipped"] += 1
            # A justificativa declarada e o motivo medido do skip são coisas distintas: a primeira
            # é o que a suíte afirma, o segundo é o que o unittest registrou. A ressalva guarda os dois.
            m["ressalvas"].append(
                f"{nome} omitido (opcional): justificativa declarada="
                f"{opcionais.get(nome) or '(ausente)'}; motivo medido={motivo}")
        else:
            m["requiredSkipped"] += 1

    resultados = list(getattr(modulo, "RESULTS", []) or [])
    m["simulated"] = sum(1 for c in resultados if c.get("class") == "SIMULACAO")
    m["unproven"] = sum(1 for c in resultados if c.get("class") == "NAO_COMPROVADO")

    m["finishedUtc"] = utc()
    m["durationS"] = round(time.time() - inicio, 3)
    m["exitCode"], m["verdict"] = _veredito(m, interrompido)
    _finalizar(m, report_path)
    return m


def _finalizar(m: dict, report_path: str | None) -> None:
    """Grava o relatório sem deixar a gravação decidir o código de saída.

    A gravação nunca rebaixa nem promove o veredito: um relatório que não pôde ser escrito
    vira `reportError`, e o `exitCode` continua sendo o da suíte. Depois de gravar, o runner
    relê o arquivo e confere `exitCode` e `verdict`; divergência vira `INCONSISTENTE`.
    """
    if not report_path:
        return
    try:
        write_report(report_path, m)
    except Exception as exc:  # noqa: BLE001 — a falha de relatório é registrada, não decide o veredito
        m["reportError"] = f"{type(exc).__name__}: {exc}"[:2000]
        return

    try:
        with open(report_path, encoding="utf-8") as fh:
            gravado = json.load(fh)
    except (OSError, json.JSONDecodeError) as exc:
        m["reportError"] = f"relatório ilegível após gravação: {exc}"[:2000]
        return

    if gravado.get("exitCode") != m["exitCode"] or gravado.get("verdict") != m["verdict"]:
        m["inconsistencia"] = (
            f"relatório gravado diverge do veredito calculado: "
            f"gravado exitCode={gravado.get('exitCode')} verdict={gravado.get('verdict')}; "
            f"calculado exitCode={m['exitCode']} verdict={m['verdict']}")
        m["exitCode"] = EXIT_INCONSISTENTE
        m["verdict"] = VERDICT_INCONSISTENTE


def _carregar_plugins(caminhos: list[str]) -> None:
    for caminho in caminhos or []:
        _carregar_modulo(caminho, "runner_plugin_" + os.path.basename(caminho).replace(".", "_"))


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        prog="continuity_runner.py",
        description="Executa uma suíte de continuidade e devolve um código de saída fiel.")
    parser.add_argument("--suite", dest="suite", default=None,
                        help="caminho do módulo de teste (unittest)")
    parser.add_argument("--report", dest="report", default=None,
                        help="caminho absoluto do relatório JSON a gravar")
    parser.add_argument("--required", dest="required", default=None,
                        help='JSON com {"required": ["test_...", ...]}')
    parser.add_argument("--mode", dest="mode", default="regressao", choices=list(MODOS),
                        help="regressao | comparativa | homologacao | diagnostico")
    parser.add_argument("--baseline", dest="baseline", default=None,
                        help="linha de base; obrigatória em comparativa e homologacao")
    parser.add_argument("--target", dest="target", default=None,
                        help="módulo sob teste, apenas para registro de hash")
    parser.add_argument("--plugin", dest="plugins", action="append", default=[],
                        help="arquivo Python carregado antes da execução (uso de teste)")
    args = parser.parse_args(argv)

    _carregar_plugins(args.plugins)

    manifesto = run_suite(args.suite, report_path=args.report, required_path=args.required,
                          mode=args.mode, baseline_path=args.baseline, target_path=args.target)
    print(json.dumps(manifesto, ensure_ascii=False))
    return int(manifesto["exitCode"])


if __name__ == "__main__":
    _aqui = os.path.dirname(os.path.abspath(__file__))
    if _aqui not in sys.path:
        sys.path.insert(0, _aqui)
    # Reimporta o próprio arquivo sob o nome canônico para que plugins de teste consigam
    # substituir `write_report` no mesmo objeto de módulo em que a execução acontece.
    _mod = importlib.import_module("continuity_runner")
    sys.exit(_mod.main(sys.argv[1:]))
