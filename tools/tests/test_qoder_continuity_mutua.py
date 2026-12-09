"""Exclusão mútua da trava sob concorrência real (MKT-FINAL-00B, Etapa L).

O contrato declara que as seções críticas de `lock-acquire`/`lock-heartbeat`/`lock-release` são
serializadas por bloqueio de arquivo do SO (`RUN.lock.guard`, `GUARD_TIMEOUT_S = 5.0`) porque
**cada comando é um processo separado** (`tools/qoder_continuity.py:34`, `:297-298`, `@guarded`
em `:475`, `:543`, `:592`). Antes desta suíte nenhum teste citava o guard: a exclusão mútua era
afirmada e nunca medida **[medido: grep `RUN.lock.guard` em `tools/tests/` = 0 ocorrências]**.

Ângulo honesto sobre o que estas asserções provam, medido por mutação (08/12/2026,
`<raiz>/.workspace/tmp/l/sonda_mutacao_guard.py` e `sonda_mutante_posse.py`):

* driver real, 2 reivindicantes de órfã → `['CLAIMED','HELD_BY_OTHER']`, 1 `RUN.lock.orphan-*`;
* **sem** `@guarded` em `cmd_lock_acquire` + janela de 0,5 s entre avaliar e substituir →
  `['CLAIMED','CLAIMED']` (dois donos, o disco fica com o último) e **2** orfãs: **MU-04 fica
  vermelha**; MU-01/02/03/05 permanecem verdes — nessas quatro quem segura o invariante é
  `O_CREAT|O_EXCL` e a checagem do par, não o guard do SO;
* com a posse revertida ao comportamento pré-Etapa L (só `runId`) → **MU-05** fica vermelha com
  `['HEARTBEATED','HEARTBEATED','HEARTBEATED','HEARTBEATED']`, junto com POS-06 da suíte de posse.

Ou seja: cada caso tem pelo menos uma remoção que o acusa, e o docstring não finge que o teste
demonstra a necessidade das três camadas ao mesmo tempo.

Cenários medidos antes de escrever os casos **[medido: `<raiz>/.workspace/tmp/l/sonda_mutua2.py`,
08/12/2026]**: 12 processos simultâneos → 1 `ACQUIRED` + 11 `HELD_BY_OTHER` (exit 0×1, exit 2×11,
0,4 s); 2 reivindicantes de trava órfã com opt-ins → 1 `CLAIMED` + 1 `HELD_BY_OTHER`, um
`RUN.lock.orphan-*` preservado com o conteúdo byte a byte da trava derrubada.

Classificação: REAL — processos separados de verdade contra o driver; as identidades são
sintéticas (SIMULACAO do *agente*, REAL do *mecanismo*).
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SUITE = os.path.join(HERE, "test_qoder_continuity.py")


def _carregar_suite_base():
    spec = importlib.util.spec_from_file_location("ctx_suite_mutua", SUITE)
    if spec is None or spec.loader is None:
        raise ImportError("não foi possível carregar " + SUITE)
    modulo = importlib.util.module_from_spec(spec)
    sys.modules["ctx_suite_mutua"] = modulo
    spec.loader.exec_module(modulo)
    return modulo


CTX = _carregar_suite_base()
TMPBASE = CTX.TMPBASE
CANDIDATE = CTX.CANDIDATE
GIT_URI = CTX.GIT_URI

LOCK_KEYS = ("sessionId", "runId", "taskId", "attemptId", "startedUtc", "heartbeatUtc", "host")
SUCESSO = ("ACQUIRED", "CLAIMED", "REACQUIRED")


def sha(path: str) -> str:
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


class TestExclusaoMutua(unittest.TestCase):
    def setUp(self):
        os.makedirs(TMPBASE, exist_ok=True)
        self.tmp = tempfile.mkdtemp(prefix="mutua-", dir=TMPBASE)
        self.repo = os.path.join(self.tmp, "checkout")
        os.makedirs(os.path.join(self.repo, ".git"), exist_ok=True)
        with open(os.path.join(self.repo, ".git", "config"), "w", encoding="utf-8") as fh:
            fh.write('[core]\n\tbare = false\n[remote "origin"]\n\turl = ' + GIT_URI + "\n")
        self.state = os.path.join(self.tmp, "state")
        os.makedirs(self.state, exist_ok=True)
        self.lock = os.path.join(self.state, "RUN.lock")

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    # ---- infraestrutura -------------------------------------------------------------
    def cmd(self, sub, sessao=None, run=None, extra=()):
        c = [sys.executable, CANDIDATE, "--root", self.state, sub]
        # --root e global (antes do subcomando); --raiz pertence ao subcomando.
        if sessao is not None:
            c += ["--session-id", sessao]
        if run is not None:
            c += ["--run-id", run]
        return c + list(extra) + ["--raiz", self.repo]

    def rodar(self, sub, sessao=None, run=None, extra=(), timeout=120):
        p = subprocess.run(self.cmd(sub, sessao, run, extra), capture_output=True, text=True,
                           cwd=self.repo, encoding="utf-8", errors="replace", timeout=timeout)
        try:
            corpo = json.loads(p.stdout)
        except (json.JSONDecodeError, ValueError):
            corpo = {"raw": (p.stdout or "").strip()[:300], "stderr": (p.stderr or "").strip()[:300]}
        return p.returncode, corpo, (p.stderr or "").strip()

    def corrida(self, comandos, timeout=180):
        """Processos simultâneos: devolve [(exit, veredito, stdout_bruto, stderr)] na ordem dada."""
        procs = [subprocess.Popen(c, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
                                  encoding="utf-8", errors="replace", cwd=self.repo)
                 for c in comandos]
        res = []
        for p in procs:
            out, err = p.communicate(timeout=timeout)
            m = re.search(r'"result":\s*"([A-Z_]+)"', out or "")
            res.append((p.returncode, m.group(1) if m else "sem-veredito", out or "", (err or "").strip()))
        return res

    def campos(self):
        with open(self.lock, encoding="utf-8") as fh:
            return dict(re.findall(r"^(\w+): (.*)$", fh.read(), re.M))

    def runId_do_payload(self, bruto):
        m = re.search(r'"runId":\s*"([^"]+)"', bruto or "")
        return m.group(1) if m else None

    # ---- casos ----------------------------------------------------------------------
    def test_mu01_aquisicao_concorrente_tem_um_solo_dono(self):
        """MU-01: oito processos disputando a mesma trava inexistente deixam exatamente um dono."""
        n = 8
        cmds = [self.cmd("lock-acquire", "SESSAO-%d" % i, "RUN-%d" % i) for i in range(n)]
        t0 = time.time()
        res = self.corrida(cmds)
        self.assertLess(time.time() - t0, 150, "corrida sem limite de tempo nao seria prova")
        self.assertEqual(len(res), n)
        vencedores = [r for r in res if r[1] in SUCESSO]
        self.assertEqual(len(vencedores), 1, {"vereditos": [r[1] for r in res],
                                             "motivo": "dois runes nunca podem possuir a mesma trava"})
        self.assertEqual(vencedores[0][0], 0, vencedores[0][:2])
        self.assertEqual({r[0] for r in res if r[1] not in SUCESSO}, {2},
                         "recusa de contrato e exit 2 (nao 0, nao 3)")
        self.assertTrue(all(not r[3] for r in res), "stderr vazio em todos os processos")
        self.assertEqual([r[1] for r in res if r[1] not in SUCESSO], ["HELD_BY_OTHER"] * (n - 1),
                         "perda de corrida se manifesta como HELD_BY_OTHER, nunca LOST_RACE")
        dono = self.campos()
        self.assertEqual(dono["runId"], self.runId_do_payload(vencedores[0][2]),
                         "o veredito do vencedor tem de coincidir com o dono gravado")
        rc, st, _ = self.rodar("lock-status")
        self.assertEqual(rc, 0, st)
        self.assertEqual((st.get("fields") or {}).get("runId"), dono["runId"],
                         "lock-status e o disco nao podem divergir depois da corrida")

    def test_mu02_a_trava_nao_fica_intercalada(self):
        """MU-02: sob corrida, o arquivo tem as sete chaves do contrato, cada uma uma vez."""
        self.corrida([self.cmd("lock-acquire", "SESSAO-%d" % i, "RUN-%d" % i) for i in range(6)])
        self.assertTrue(os.path.exists(self.lock))
        with open(self.lock, encoding="utf-8") as fh:
            bruto = fh.read()
        campos = self.campos()
        self.assertEqual(sorted(campos), sorted(LOCK_KEYS),
                         "RUN.lock e texto `chave: valor` de sete chaves: nada falta, nada sobra")
        for chave in LOCK_KEYS:
            self.assertEqual(bruto.count(chave + ":"), 1, "escrita intercalada duplicaria " + chave)
        self.assertNotIn("{", bruto, "a trava nunca e JSON (contrato §7)")

    def test_mu03_release_concorrente_só_pertence_ao_dono(self):
        """MU-03: dono e dois intrusos liberando ao mesmo tempo — remove o dono, uma vez só."""
        rc, out, _ = self.rodar("lock-acquire", "SESSAO-A", "RUN-A")
        self.assertEqual((rc, out.get("result")), (0, "ACQUIRED"), out)
        res = self.corrida([self.cmd("lock-release", "SESSAO-A", "RUN-A"),
                            self.cmd("lock-release", "SESSAO-B", "RUN-A"),
                            self.cmd("lock-release", "SESSAO-C", "RUN-A")])
        vereditos = [r[1] for r in res]
        # O veredito exato dos intrusos depende da agenda do SO: quem chega antes da remoção vê a
        # trava alheia (NOT_OWNER, exit 2), quem chega depois não vê nada (NO_LOCK, exit 0, porque
        # o arquivo já se foi por ato do dono). O invariante travado aqui é o que não muda: um
        # intruso jamais é creditado como quem liberou a trava.
        self.assertEqual((res[0][0], res[0][1]), (0, "RELEASED"), {"vereditos": vereditos,
                         "motivo": "o dono liberando a propria trava tem de conseguir"})
        self.assertEqual(vereditos.count("RELEASED"), 1, {"vereditos": vereditos,
                        "motivo": "release de nao-dono jamais remove a trava"})
        for r in res[1:]:
            self.assertIn(r[1], ("NOT_OWNER", "NO_LOCK"), {"veredito": r[1],
                            "motivo": "intruso nunca aparece como RELEASED"})
            self.assertEqual(r[0], 2 if r[1] == "NOT_OWNER" else 0,
                             {"veredito": r[1], "exit": r[0]})
        self.assertFalse(os.path.exists(self.lock), "o dono liberou: a trava sai do disco")

    def test_mu04_reivindicacao_de_orfa_concorrente_preserva_a_evidencia(self):
        """MU-04: dois reivindicantes de uma trava reivindicável — um entra, a evidência fica."""
        rc, _, _ = self.rodar("lock-acquire", "SESSAO-ANT", "RUN-ANT")
        self.assertEqual(rc, 0)
        # A idade da trava vem de `heartbeatAgeMin = round((agora - heartbeatUtc) / 60, 2)`
        # (`tools/qoder_continuity.py:430`): reinvindicar na mesma fração de segundo em que ela foi
        # criada arredonda para 0,00 e `c0_idade_acima_de_max_age` fica falsa com --max-age-min 0.
        # Os 2 s abaixo não são pausa de cortesia — são a condição de contorno do cenário órfão.
        time.sleep(2.0)
        antes = sha(self.lock)
        opt = ["--no-running-item", "--session-inactive", "--max-age-min", "0",
               "--heartbeat-interval-min", "0"]
        res = self.corrida([self.cmd("lock-acquire", "SESSAO-X0", "RUN-X0", opt),
                            self.cmd("lock-acquire", "SESSAO-X1", "RUN-X1", opt)])
        vencedores = [r for r in res if r[1] in SUCESSO]
        self.assertEqual(len(vencedores), 1, {"vereditos": [r[1] for r in res],
                                             "motivo": "dois reivindicantes nao viram dois donos"})
        self.assertEqual({r[0] for r in res if r[1] not in SUCESSO}, {2})
        orfas = [f for f in os.listdir(self.state) if f.startswith("RUN.lock.orphan-")]
        self.assertEqual(len(orfas), 1, "a trava derrubada e preservada exatamente uma vez")
        self.assertEqual(sha(os.path.join(self.state, orfas[0])), antes,
                         "a evidencia preservada e a trava antiga, byte a byte")
        self.assertNotEqual(sha(self.lock), antes, "o vencedor trocou a trava")
        novo = self.campos()
        self.assertEqual(novo["runId"], self.runId_do_payload(vencedores[0][2]))
        self.assertEqual(novo["sessionId"], "SESSAO-" + novo["runId"].split("-")[-1])

    def test_mu05_heartbeat_de_intruso_nao_segura_a_trava_na_corrida(self):
        """MU-05: quatro heartbeats de intruso (so runId) em paralelo com o dono do run."""
        rc, _, _ = self.rodar("lock-acquire", "SESSAO-A", "RUN-A")
        self.assertEqual(rc, 0)
        hb_antes = self.campos()["heartbeatUtc"]
        res = self.corrida([self.cmd("lock-heartbeat", "SESSAO-INTRU-%d" % i, "RUN-A")
                            for i in range(4)] + [self.cmd("lock-heartbeat", "SESSAO-A", "RUN-A")])
        self.assertEqual([r[1] for r in res[:4]], ["NOT_OWNER"] * 4,
                         {"vereditos": [r[1] for r in res]})
        self.assertEqual({r[0] for r in res[:4]}, {2}, {"vereditos": [r[1] for r in res]})
        self.assertEqual((res[4][0], res[4][1]), (0, "HEARTBEATED"), {"vereditos": [r[1] for r in res]})
        agora = self.campos()
        self.assertEqual(agora["sessionId"], "SESSAO-A")
        self.assertGreaterEqual(agora["heartbeatUtc"], hb_antes)
        self.assertTrue(os.path.exists(self.lock), "nenhum dos cinco pode apagar a trava")


if __name__ == "__main__":
    unittest.main(verbosity=2)
