"""Hardening do Q06-F01 e consumidores do histórico (MKT-FINAL-00B, Etapa K.7).

A Etapa K.7 auditou dez pontos do mecanismo `measured_snapshot` / `confront_declared` /
`declaredUnverified` / `stamp_state_released` / idempotência por `eventId`. Esta suíte fixa as
correções DELIMITADAS que a auditoria provou necessárias e que não enfraquecem proteção alguma:

  * `measured_snapshot` não pode fabricar estado medido. Um `BLOCKERS.json` corrompido, sem a
    chave `circuit`, ou com `circuit.state` fora do enum é estado DESCONHECIDO — nunca `CLOSED`.
    Antes da correção, um arquivo corrompido era medido como `CLOSED`: isso gravava um fato
    falso no histórico e recusava um `CIRCUIT_OPEN` legítimo por "contradição".
  * Referência de evidência que resolve para um DIRETÓRIO é recusada com motivo estruturado, em
    vez de derrubar o driver em `ERROR PermissionError`.
  * Os consumidores do histórico (`classify_history_row`, `history-read --contract`,
    `closure-status`) têm de expor `declaredUnverified` e `measuredState`. Antes, o adaptador
    oficial de leitura descartava os dois campos: uma linha com declaração não confrontada
    aparecia indistinguível de uma linha plenamente confrontada.
  * `closure-status` não pode afirmar `estado-escrito-sem-evento-final` quando o evento final
    existe e o estado pertence a outro run, nem declarar fechamento sem sinalizar um
    `CURRENT-STATE.json` cujo carimbo de liberação nunca foi aplicado.

O histórico bruto nunca é reescrito: `k7_18` prova que todas as leituras são somente-leitura.

O alvo pode ser trocado por `QODER_CTX_ALVO` para rodar contra o driver ativo e observar o
vermelho.
"""
from __future__ import annotations

import importlib.util
import json
import os
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SUITE_CTB = os.path.join(HERE, "test_qoder_continuity_contabilidade.py")

_spec = importlib.util.spec_from_file_location("ctb_suite_k7", SUITE_CTB)
CTB = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(CTB)

Base = CTB.Base
h2 = CTB.h2
write = CTB.write
sha256_file = CTB.sha256_file

REFUSA_NAO_ARQUIVO = "evidencia-nao-e-arquivo"
STAGE_OUTRO_RUN = "estado-de-outro-run"
PENDENTE_CARIMBO = "carimbo-de-liberacao"


def blockers_raw(state: str, texto: str) -> None:
    write(os.path.join(state, "BLOCKERS.json"), texto)


class TestMedicaoDeCircuito(Base):
    """P1/P2 — o que o mecanismo MEDE não pode ser inventado a partir de um arquivo ilegível."""

    def test_k7_01_blockers_corrompido_nao_vira_circuito_fechado(self):
        blockers_raw(self.state, "{ nao é json")
        rc, out = self.append(h2(result="CIRCUIT_OPEN", verdict="circuito aberto"))
        self.assertEqual((rc, out.get("result")), (0, "APPENDED"), out)
        row = self.appended()[0]
        self.assertEqual(row["measuredState"]["circuit"]["state"], "DESCONHECIDO", row)
        self.assertEqual(row["measuredState"]["circuit"]["source"], "corrompido", row)
        self.assertEqual(row["declaredUnverified"], ["circuit"], row)

    def test_k7_02_blockers_corrompido_com_resultado_comum(self):
        blockers_raw(self.state, "{ nao é json")
        rc, out = self.append(h2())
        self.assertEqual((rc, out.get("result")), (0, "APPENDED"), out)
        row = self.appended()[0]
        self.assertEqual(row["measuredState"]["circuit"]["state"], "DESCONHECIDO", row)
        self.assertIs(row["measuredState"]["distincao"]["estadoAindaDesconhecido"], True, row)
        # nada foi declarado sobre o circuito: nada entra em declaredUnverified
        self.assertEqual(row["declaredUnverified"], [], row)

    def test_k7_03_blockers_sem_chave_circuit(self):
        blockers_raw(self.state, json.dumps(
            {"schema": "qoder-foundation/blockers@1", "events": [], "blockers": {}}))
        rc, out = self.append(h2())
        self.assertEqual((rc, out.get("result")), (0, "APPENDED"), out)
        row = self.appended()[0]
        self.assertEqual(row["measuredState"]["circuit"]["state"], "DESCONHECIDO", row)
        self.assertEqual(row["measuredState"]["circuit"]["source"], "sem-circuit", row)

    def test_k7_04_circuit_fora_do_enum(self):
        blockers_raw(self.state, json.dumps(
            {"schema": "qoder-foundation/blockers@1", "events": [], "blockers": {},
             "circuit": {"state": "BANANA", "opens": 0}}))
        rc, out = self.append(h2())
        self.assertEqual((rc, out.get("result")), (0, "APPENDED"), out)
        row = self.appended()[0]
        self.assertEqual(row["measuredState"]["circuit"]["state"], "DESCONHECIDO", row)
        self.assertEqual(row["measuredState"]["circuit"]["source"], "estado-fora-do-enum", row)
        self.assertEqual(row["measuredState"]["circuit"].get("registrado"), "BANANA", row)

    def test_k7_05_circuito_fechado_valido_continua_medido(self):
        """Não regressão de J-01: fixture explícita continua medida como CLOSED."""
        self.blockers_closed()
        rc, out = self.append(h2())
        self.assertEqual((rc, out.get("result")), (0, "APPENDED"), out)
        row = self.appended()[0]
        self.assertEqual(row["measuredState"]["circuit"]["state"], "CLOSED", row)
        self.assertEqual(row["measuredState"]["circuit"]["source"], "BLOCKERS.json", row)
        self.assertEqual(row["declaredUnverified"], [], row)
        self.assertIs(row["measuredState"]["distincao"]["estadoAindaDesconhecido"], False, row)

    def test_k7_06_circuito_aberto_valido_continua_medido(self):
        """Não regressão de J-03: circuito OPEN medido sustenta CIRCUIT_OPEN sem ressalva."""
        blockers_raw(self.state, json.dumps(
            {"schema": "qoder-foundation/blockers@1", "events": [], "blockers": {},
             "circuit": {"state": "OPEN", "opens": 2}}))
        rc, out = self.append(h2(result="CIRCUIT_OPEN", verdict="circuito aberto"))
        self.assertEqual((rc, out.get("result")), (0, "APPENDED"), out)
        row = self.appended()[0]
        self.assertEqual(row["measuredState"]["circuit"]["state"], "OPEN", row)
        self.assertEqual(row["declaredUnverified"], [], row)

    def test_k7_07_ausencia_continua_desconhecida(self):
        """Não regressão de J-13: arquivo ausente segue DESCONHECIDO com source 'ausente'."""
        rc, out = self.append(h2(result="CIRCUIT_OPEN", verdict="circuito aberto"))
        self.assertEqual((rc, out.get("result")), (0, "APPENDED"), out)
        row = self.appended()[0]
        self.assertEqual(row["measuredState"]["circuit"]["state"], "DESCONHECIDO", row)
        self.assertEqual(row["measuredState"]["circuit"]["source"], "ausente", row)
        self.assertEqual(row["declaredUnverified"], ["circuit"], row)


class TestEvidenciaNaoArquivo(Base):
    """P6 — referência de evidência que não é arquivo regular."""

    def test_k7_08_evidencia_diretorio_e_recusada(self):
        os.makedirs(os.path.join(self.repo, "pasta-de-evidencia"), exist_ok=True)
        rc, out = self.append(h2(evidence=["pasta-de-evidencia"]))
        self.assertEqual(rc, 2, out)
        self.assertEqual(out.get("result"), "REFUSED", out)
        self.assertIn(REFUSA_NAO_ARQUIVO, out.get("reasons") or [], out)
        self.assertEqual(self.appended(), [], "recusa não pode ter gravado linha")

    def test_k7_09_evidencia_arquivo_continua_aceita(self):
        rc, out = self.append(h2())
        self.assertEqual((rc, out.get("result")), (0, "APPENDED"), out)
        self.assertEqual(len(self.appended()), 1, self.appended())


class TestConsumidoresDoHistorico(Base):
    """declaredUnverified nunca pode contar como fato medido nem como aprovação."""

    def test_k7_10_classify_expoe_declaracao_nao_confrontada(self):
        rc, out = self.append(h2(result="CIRCUIT_OPEN", verdict="circuito aberto"))
        self.assertEqual((rc, out.get("result")), (0, "APPENDED"), out)
        rc2, out2 = self.drive(["history-read", "--contract"])
        self.assertEqual((rc2, out2.get("result")), (0, "OK"), out2)
        linha = (out2.get("rows") or [])[0]
        self.assertEqual(linha.get("declaredUnverified"), ["circuit"], linha)
        self.assertEqual(linha.get("measuredState", {}).get("circuit", {}).get("state"),
                         "DESCONHECIDO", linha)

    def test_k7_11_history_read_conta_linhas_nao_confrontadas(self):
        self.append(h2(result="CIRCUIT_OPEN", verdict="circuito aberto"))
        self.append(h2(eventId="ev-2", verdict="transicao ok"))
        rc, out = self.drive(["history-read", "--contract"])
        self.assertEqual((rc, out.get("result")), (0, "OK"), out)
        self.assertEqual(out.get("total"), 2, out)
        self.assertEqual(out.get("naoConfrontadas"), 1, out)

    def test_k7_12_closure_status_expoe_declaracao_nao_confrontada(self):
        self.append(h2(result="CIRCUIT_OPEN", verdict="circuito aberto"))
        rc, out = self.drive(["closure-status"])
        self.assertEqual(rc, 0, out)
        self.assertEqual(out.get("declaredUnverified"), ["circuit"], out)
        self.assertIs(out.get("naoConfrontado"), True, out)

    def test_k7_13_closure_status_sem_declaracao_pendente(self):
        self.blockers_closed()
        self.append(h2())
        rc, out = self.drive(["closure-status"])
        self.assertEqual(rc, 0, out)
        self.assertEqual(out.get("declaredUnverified"), [], out)
        self.assertIs(out.get("naoConfrontado"), False, out)

    def test_k7_14_closure_status_nao_afirma_evento_final_inexistente(self):
        self.acquire(run_id="r1")
        rc, out = self.drive(["state-write", "--json",
                              CTB.state_payload(ownerRunId="r9", ownerSessionId="s9")])
        self.assertEqual(rc, 0, out)
        rc, out = self.append(h2(lockReleased=False, verdict="posse mantida"))
        self.assertEqual((rc, out.get("result")), (0, "APPENDED"), out)
        rc, out = self.drive(["closure-status"])
        self.assertIs(out.get("finalEvent"), True, out)
        self.assertEqual(out.get("result"), "PARTIAL_CLOSURE", out)
        self.assertEqual(out.get("stage"), STAGE_OUTRO_RUN, out)
        self.assertEqual(out.get("pending"), ["lock-release"], out)

    def test_k7_15_closure_status_sinaliza_estado_sem_carimbo(self):
        """Interrupção entre o unlink da trava e o carimbo: o estado ainda afirma posse."""
        self.acquire(run_id="r1")
        rc, out = self.drive(["state-write", "--json", CTB.state_payload(lockReleased=False),
                              "--lock-root", self.state])
        self.assertEqual(rc, 0, out)
        rc, out = self.append(h2(lockReleased=False, verdict="posse mantida"))
        self.assertEqual((rc, out.get("result")), (0, "APPENDED"), out)
        os.unlink(os.path.join(self.state, "RUN.lock"))
        rc, out = self.drive(["closure-status"])
        self.assertEqual(rc, 0, out)
        self.assertIs(out.get("estadoSemCarimbo"), True, out)
        self.assertIn(PENDENTE_CARIMBO, out.get("pending") or [], out)

    def test_k7_16_closure_status_carimbado_nao_sinaliza(self):
        """Não regressão de J-09: liberação correta deixa o estado carimbado."""
        self.blockers_closed()
        self.acquire(run_id="r1")
        self.drive(["state-write", "--json", CTB.state_payload(lockReleased=False),
                    "--lock-root", self.state])
        self.append(h2(lockReleased=False, verdict="posse mantida"))
        rc, out = self.release()
        self.assertEqual(rc, 0, out)
        rc, out = self.drive(["closure-status"])
        self.assertEqual((rc, out.get("result")), (0, "CLOSED"), out)
        self.assertIs(out.get("estadoSemCarimbo"), False, out)
        self.assertEqual(out.get("pending"), [], out)


class TestIdempotenciaEHistoricoBruto(Base):
    def test_k7_17_idempotencia_por_eventid_preservada(self):
        ev = h2()
        rc, out = self.append(ev)
        self.assertEqual((rc, out.get("result")), (0, "APPENDED"), out)
        rc, out = self.append(ev)
        self.assertEqual((rc, out.get("result")), (0, "DUPLICATE_IGNORED"), out)
        self.assertEqual(len(self.appended()), 1, self.appended())
        rc, out = self.append(h2(result="VALIDATED", verdict="divergente"))
        self.assertEqual((rc, out.get("result")), (2, "REFUSED"), out)
        self.assertEqual(out.get("reason"), "evento-duplicado-divergente", out)
        self.assertEqual(len(self.appended()), 1, self.appended())

    def test_k7_18_leituras_nao_alteram_historico_bruto(self):
        self.blockers_closed()
        self.append(h2())
        self.append(h2(eventId="ev-2", result="CIRCUIT_OPEN", verdict="circuito aberto"))
        path = os.path.join(self.state, "RUN-HISTORY.jsonl")
        antes = sha256_file(path)
        for args in (["history-read"], ["history-read", "--contract"], ["history-verify"],
                     ["closure-status"], ["state-read"], ["lock-status"]):
            self.drive(args)
        self.assertEqual(sha256_file(path), antes,
                         "nenhuma leitura pode reescrever o histórico bruto")


if __name__ == "__main__":
    unittest.main(verbosity=2)
