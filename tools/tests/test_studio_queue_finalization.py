"""Regressao do I-22 (operacao I-005): excecao na finalizacao nao pode deixar item em running.

Reproduz o mecanismo observado no E2E da I-004: o render do filho conclui, a finalizacao do
worker levanta excecao, o `_worker_loop` a engolia silenciosamente e o item permanecia
`running` para sempre, exigindo restart + `recover_on_startup`.
"""

import io
import json
import os
import shutil
import sys
import tempfile
import time
import unittest
from contextlib import redirect_stderr

ROOT = os.path.realpath(os.path.join(os.path.dirname(__file__), '..', '..'))
TOOLS = os.path.join(ROOT, 'tools')
if TOOLS not in sys.path:
    sys.path.insert(0, TOOLS)

import build_video
import studio_queue
import video_studio


TERMINAL = ('completed', 'failed', 'cancelled', 'interrupted')


def _tools_available():
    try:
        build_video.get_ffmpeg()
        build_video.get_ffprobe()
        return True
    except build_video.DeliveryError:
        return False


class TestQueueFinalizationLiveness(unittest.TestCase):
    def setUp(self):
        if not _tools_available():
            self.skipTest('FFmpeg/FFprobe indisponivel')
        scratch = os.path.join(ROOT, '.workspace', 'tmp')
        os.makedirs(scratch, exist_ok=True)
        self.tmp_root = tempfile.mkdtemp(prefix='t_i005_liveness_', dir=scratch)
        self.work_ids = []
        self.project_files = []
        self.studios = []

    def tearDown(self):
        for st in self.studios:
            try:
                st.close()
            except Exception:
                pass
        for wid in self.work_ids:
            shutil.rmtree(os.path.join(ROOT, '.workspace', 'studio', 'works', wid), ignore_errors=True)
        for pfile in self.project_files:
            if os.path.exists(pfile):
                try:
                    os.remove(pfile)
                except OSError:
                    pass
        shutil.rmtree(self.tmp_root, ignore_errors=True)

    def _make_studio(self, auto_start=True):
        st = video_studio.Studio(ROOT, 0, auto_start_queue=False)
        st.queue = studio_queue.StudioQueue(st, auto_start=auto_start, db_path=os.path.join(self.tmp_root, 'queue.sqlite'))
        self.studios.append(st)
        return st

    def _seed_work(self, studio, work_id):
        import subprocess
        self.work_ids.append(work_id)
        shutil.rmtree(os.path.join(ROOT, '.workspace', 'studio', 'works', work_id), ignore_errors=True)
        proj_res = studio.create_project({
            'schemaVersion': 1,
            'id': f'liveness-{work_id}',
            'name': f'Projeto {work_id}',
            'locale': 'pt-BR',
            'timezone': 'America/Sao_Paulo',
            'brandTheme': 'marca-salao',
            'assetRoot': f'.workspace/studio/works/{work_id}/media',
            'contentPolicies': {
                'requireApprovedBriefing': True,
                'requireApprovedScript': True,
                'prohibitPersonalData': True,
                'requireFunctionalEvidence': True,
            },
            'outputProfiles': ['instagram-reels-video'],
        })
        project = proj_res['path']
        self.project_files.append(studio.confine(project))
        opened = studio.create_work({'id': work_id, 'name': f'Trabalho {work_id}', 'project': project, 'template': 'marca-salao'})
        work = opened['work']
        clip_abs = studio.confine(f"{work['paths']['mediaDir']}/clip-v1.mp4")
        os.makedirs(os.path.dirname(clip_abs), exist_ok=True)
        res = subprocess.run([
            build_video.get_ffmpeg(), '-y', '-f', 'lavfi', '-i', 'color=c=blue:s=1080x1920:r=30:d=2.0',
            '-pix_fmt', 'yuv420p', '-c:v', 'libx264', '-an', clip_abs,
        ], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=120)
        self.assertEqual(res.returncode, 0, res.stderr[-400:])
        return work

    def _wait_terminal(self, queue, item_id, timeout=180.0):
        deadline = time.monotonic() + timeout
        last = None
        while time.monotonic() < deadline:
            last = queue.get_item(item_id)
            if last['status'] in TERMINAL:
                return last
            time.sleep(0.5)
        self.fail(f'item {item_id} nao atingiu estado terminal em {timeout}s; ultimo={last["status"]}')

    def test_01_excecao_na_finalizacao_leva_a_estado_terminal(self):
        """Aborto depois da promocao nao pode deixar o item preso em running.

        A promocao ja ocorreu quando o hook dispara, entao a reconciliacao em
        runtime deve concluir o item pelo mesmo criterio do restart — com a
        evidencia checada em disco, sem reivindicar entrega inexistente.
        """
        studio = self._make_studio()
        wid = f'i005-stranded-{os.getpid()}'
        self._seed_work(studio, wid)

        def boom(item_row, attempt_row):
            raise RuntimeError('falha simulada na finalizacao (I-005)')

        studio.queue._test_before_record_completion = boom
        err_buf = io.StringIO()
        with redirect_stderr(err_buf):
            batch = studio.queue.enqueue_batch(
                [{'workId': wid, 'modality': 'video', 'profileId': 'instagram-reels-video'}],
                idempotency_key=f'i005-stranded-{os.getpid()}')
            item_id = batch['items'][0]['itemId']
            settled = self._wait_terminal(studio.queue, item_id)

        self.assertNotEqual(settled['status'], 'running', 'item permaneceu running apos excecao na finalizacao')
        self.assertEqual(settled['status'], 'completed', f'promocao comprovada nao foi reconciliada: {settled}')
        self.assertIn('Traceback', err_buf.getvalue(), 'excecao da finalizacao nao foi registrada em log')
        manifest = settled.get('deliveryManifestPath')
        self.assertTrue(manifest, f'entrega sem manifesto: {settled}')
        self.assertTrue(os.path.exists(studio.confine(manifest)), f'manifesto declarado ausente: {manifest}')

    def test_02_aborto_durante_comprovacao_nao_promove_entrega(self):
        """Sem promocao comprovavel, o item termina como falha estruturada, nao como sucesso.

        Distingue conclusao de falha: a reconciliacao nao pode inventar entrega
        quando a verificacao da tentativa tambem aborta.
        """
        studio = self._make_studio()
        wid = f'i005-unproven-{os.getpid()}'
        self._seed_work(studio, wid)

        def boom_verify(item_row, attempt_row):
            raise RuntimeError('falha simulada na comprovacao de promocao (I-005)')

        studio.queue._verify_attempt_promotion = boom_verify
        err_buf = io.StringIO()
        with redirect_stderr(err_buf):
            batch = studio.queue.enqueue_batch(
                [{'workId': wid, 'modality': 'video', 'profileId': 'instagram-reels-video'}],
                idempotency_key=f'i005-unproven-{os.getpid()}')
            item_id = batch['items'][0]['itemId']
            settled = self._wait_terminal(studio.queue, item_id)

        self.assertNotEqual(settled['status'], 'running', 'item sem promocao comprovada ficou running')
        self.assertEqual(settled['status'], 'interrupted', f'resulto inesperado: {settled}')
        self.assertEqual(settled.get('errorCode'), 'EXECUTION_ABORTED', f'sem erro estruturado: {settled}')
        self.assertIsNone(settled.get('deliveryManifestPath'), f'entrega nao comprovada promovida: {settled}')
        self.assertIn('Traceback', err_buf.getvalue(), 'aborto da comprovacao nao foi registrado em log')
        # Recuperação: o item liquidado aceita nova tentativa sem restart.
        studio.queue.stop_executor()
        retried = studio.queue.retry_item(item_id, use_current=False)
        self.assertEqual(retried['status'], 'queued', f'item liquidado nao reencaminhavel: {retried}')

    def test_03_estado_terminal_sem_artefato_de_status(self):
        """A falha do proprio artefato de status nao pode manter o item preso.

        Simula o pior caso: o aborto na finalizacao e, a partir dai, a gravacao de
        export-status tambem falha. A garantia de vivacidade tem de sobreviver por
        meio do estado no banco, sem reivindicar entrega.
        """
        studio = self._make_studio()
        wid = f'i005-lastresort-{os.getpid()}'
        self._seed_work(studio, wid)

        def boom(item_row, attempt_row):
            def broken_status_write(dir_rel, payload):
                raise OSError('disco indisponivel (I-005)')

            studio._write_export_status = broken_status_write
            raise RuntimeError('falha simulada na finalizacao (I-005)')

        studio.queue._test_before_record_completion = boom
        err_buf = io.StringIO()
        with redirect_stderr(err_buf):
            batch = studio.queue.enqueue_batch(
                [{'workId': wid, 'modality': 'video', 'profileId': 'instagram-reels-video'}],
                idempotency_key=f'i005-lastresort-{os.getpid()}')
            item_id = batch['items'][0]['itemId']
            settled = self._wait_terminal(studio.queue, item_id)

        self.assertEqual(settled['status'], 'interrupted', f'item preso apos falha em serie: {settled}')
        self.assertEqual(settled.get('errorCode'), 'EXECUTION_ABORTED', f'sem erro estruturado: {settled}')
        self.assertIsNone(settled.get('deliveryManifestPath'), f'entrega reivindicada sem registro: {settled}')
        log = err_buf.getvalue()
        self.assertIn('RuntimeError: falha simulada na finalizacao (I-005)', log,
                      'o aborto original nao foi registrado em log')
        # Cada camada que falhou precisa aparecer: reconciliacao e registro de falha.
        self.assertGreaterEqual(log.count('OSError: disco indisponivel (I-005)'), 2,
                                f'camadas de liquidacao sem registro: {log[:1500]}')

    def test_04_worker_segue_apos_falha_de_finalizacao(self):
        studio = self._make_studio()
        wid = f'i005-continue-{os.getpid()}'
        self._seed_work(studio, wid)
        calls = {'n': 0}

        def boom_once(item_row, attempt_row):
            calls['n'] += 1
            if calls['n'] == 1:
                raise RuntimeError('falha simulada na primeira finalizacao (I-005)')

        studio.queue._test_before_record_completion = boom_once
        first = studio.queue.enqueue_batch(
            [{'workId': wid, 'modality': 'video', 'profileId': 'instagram-reels-video'}],
            idempotency_key=f'i005-continue-a-{os.getpid()}')
        first_item = self._wait_terminal(studio.queue, first['items'][0]['itemId'])
        self.assertIn(first_item['status'], TERMINAL)

        second = studio.queue.enqueue_batch(
            [{'workId': wid, 'modality': 'video', 'profileId': 'instagram-reels-video'}],
            idempotency_key=f'i005-continue-b-{os.getpid()}')
        second_item = self._wait_terminal(studio.queue, second['items'][0]['itemId'])
        self.assertEqual(second_item['status'], 'completed', f'worker parou de processar: {second_item}')
        self.assertTrue(second_item.get('deliveryManifestPath'))

    def test_05_staging_nao_persiste_apos_excecao_na_finalizacao(self):
        studio = self._make_studio()
        wid = f'i005-staging-{os.getpid()}'
        self._seed_work(studio, wid)
        attempt_box = {}

        def boom_and_capture(item_row, attempt_row):
            attempt_box['staging'] = attempt_row['staging_dir']
            raise RuntimeError('falha simulada com staging (I-005)')

        studio.queue._test_before_record_completion = boom_and_capture
        batch = studio.queue.enqueue_batch(
            [{'workId': wid, 'modality': 'video', 'profileId': 'instagram-reels-video'}],
            idempotency_key=f'i005-staging-{os.getpid()}')
        settled = self._wait_terminal(studio.queue, batch['items'][0]['itemId'])
        self.assertIn(settled['status'], TERMINAL)
        staging = attempt_box.get('staging')
        if staging:
            leftovers = []
            for _dirpath, _dirnames, filenames in os.walk(staging):
                leftovers.extend(filenames)
            self.assertEqual(leftovers, [], f'arquivos de trabalho retidos sem registro: {leftovers[:5]}')

    def test_06_liquidacao_nao_rebaixa_item_ja_terminal(self):
        """Execucao e conclusao sao estados distintos: aborto posterior nao reescreve resultado.

        Se a liquidacao rebaixasse um item ja `completed`, a fila perderia a entrega
        registrada por causa de um erro de contabilizacao posterior ao termo.
        """
        studio = self._make_studio(auto_start=False)
        wid = f'i005-no-downgrade-{os.getpid()}'
        self._seed_work(studio, wid)
        batch = studio.queue.enqueue_batch(
            [{'workId': wid, 'modality': 'video', 'profileId': 'instagram-reels-video'}],
            idempotency_key=f'i005-no-downgrade-{os.getpid()}')
        item_id = batch['items'][0]['itemId']

        def executed_then_raise(item_row, attempt_row):
            with studio.queue._connect() as conn:
                conn.execute("UPDATE queue_items SET status='completed' WHERE item_id=?",
                             (item_row['item_id'],))
                conn.commit()
            raise RuntimeError('aborto depois de registrar a conclusao (I-005)')

        studio.queue._execute_item = executed_then_raise
        err_buf = io.StringIO()
        with redirect_stderr(err_buf):
            self.assertTrue(studio.queue.run_once())

        row = studio.queue.get_item(item_id)
        self.assertEqual(row['status'], 'completed', f'conclusao foi rebaixada: {row}')
        self.assertIsNone(row.get('errorCode'), f'erro aplicado sobre item concluido: {row}')


    def _claim_without_render(self, studio, wid):
        """Reserva um item (running + tentativa + staging) sem executar o filho."""
        batch = studio.queue.enqueue_batch(
            [{'workId': wid, 'modality': 'video', 'profileId': 'instagram-reels-video'}],
            idempotency_key=f'{wid}')
        item_id = batch['items'][0]['itemId']
        return item_id, studio.queue._claim_next_item()

    def test_07_reconciliacao_nao_promove_sem_evidencia(self):
        """Sem manifesto nem artefatos da tentativa, o resultado nunca e sucesso.

        Estado, erro e historico precisam ficar coerentes: item e tentativa
        interrompidos pelo mesmo codigo, sem campos de entrega.
        """
        studio = self._make_studio(auto_start=False)
        wid = f'i005-no-evidence-{os.getpid()}'
        self._seed_work(studio, wid)
        item_id, (item_row, attempt_row) = self._claim_without_render(studio, wid)
        self.assertEqual(item_row['status'], 'running')

        studio.queue._reconcile_running_item(item_row)

        row = studio.queue.get_item(item_id)
        self.assertEqual(row['status'], 'interrupted', f'resulto sem evidencia: {row}')
        self.assertEqual(row.get('errorCode'), 'INTERRUPTED_INCONCLUSIVE', f'erro incoerente: {row}')
        self.assertIsNone(row.get('deliveryManifestPath'), f'entrega promovida sem manifesto: {row}')
        self.assertIsNone(row.get('deliveryVersionId'), f'versao de revisao criada sem entrega: {row}')
        with studio.queue._connect() as conn:
            att = conn.execute('SELECT * FROM queue_attempts WHERE attempt_id=?',
                               (attempt_row['attempt_id'],)).fetchone()
        self.assertEqual(att['status'], 'interrupted', 'tentativa ficou incoerente com o item')
        self.assertEqual(att['error_code'], 'INTERRUPTED_INCONCLUSIVE', 'histórico sem o mesmo erro do item')

    def test_08_reconciliacao_e_por_item_e_nao_altera_vizinhos(self):
        """A liquidacao em runtime atuou so sobre o item abortado.

        Se ela varresse os `running` do banco, um item de outra tentativa viva
        seria rebaixado sem nenhum erro proprio.
        """
        studio = self._make_studio(auto_start=False)
        wid = f'i005-scoped-{os.getpid()}'
        self._seed_work(studio, wid)
        mine_id, (item_row, _attempt_row) = self._claim_without_render(studio, wid)

        # Um segundo item, colocado em running por outro caminho, fica de fora.
        other = studio.queue.enqueue_batch(
            [{'workId': wid, 'modality': 'video', 'profileId': 'instagram-reels-video'}],
            idempotency_key=f'{wid}-vizinho')
        other_id = other['items'][0]['itemId']
        with studio.queue._db_lock:
            conn = studio.queue._connect()
            try:
                conn.execute('BEGIN IMMEDIATE')
                conn.execute("UPDATE queue_items SET status='running' WHERE item_id=?", (other_id,))
                conn.execute('COMMIT')
            except Exception:
                conn.execute('ROLLBACK')
                raise
            finally:
                conn.close()

        studio.queue._reconcile_running_item(item_row)

        self.assertEqual(studio.queue.get_item(mine_id)['status'], 'interrupted', 'item alvo nao liquidado')
        self.assertEqual(studio.queue.get_item(other_id)['status'], 'running', 'item vizinho foi tocado pela conciliacao')

    def test_09_ultimo_recurso_no_banco_mantem_invariantes(self):
        """A gravacao direta no banco liquida item e tentativa juntos, sem entregar nada.

        E o caminho usado quando ate o artefato de status falha; precisa manter a
        consistencia entre item, tentativa, lote e erro.
        """
        studio = self._make_studio(auto_start=False)
        wid = f'i005-force-{os.getpid()}'
        self._seed_work(studio, wid)
        item_id, (item_row, attempt_row) = self._claim_without_render(studio, wid)

        def broken_status_write(dir_rel, payload):
            raise OSError('disco indisponivel (I-005)')

        studio._write_export_status = broken_status_write
        err_buf = io.StringIO()
        with redirect_stderr(err_buf):
            studio.queue._force_interrupted_status(
                item_row, attempt_row, 'EXECUTION_ABORTED', 'aborto simulado (I-005)')

        row = studio.queue.get_item(item_id)
        self.assertEqual(row['status'], 'interrupted', f'ultimo recurso nao liquidou: {row}')
        self.assertEqual(row.get('errorCode'), 'EXECUTION_ABORTED', f'sem erro estruturado: {row}')
        self.assertIsNone(row.get('deliveryManifestPath'), f'entrega indevida no ultimo recurso: {row}')
        with studio.queue._connect() as conn:
            att = conn.execute('SELECT * FROM queue_attempts WHERE attempt_id=?',
                               (attempt_row['attempt_id'],)).fetchone()
        self.assertEqual(att['status'], 'interrupted', 'tentativa divergiu do item')
        self.assertEqual(att['error_code'], 'EXECUTION_ABORTED')
        self.assertIsNotNone(row.get('finishedAt'), 'item terminal sem marca de termino')
        # Reencaminhavel sem restart.
        self.assertEqual(studio.queue.retry_item(item_id, use_current=False)['status'], 'queued')


if __name__ == '__main__':
    unittest.main(verbosity=2)
