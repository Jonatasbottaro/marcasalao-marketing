"""Testes de regressao da sincronizacao pura entre o painel e o estado do trabalho.

Cobrem dois defeitos da I-015 corrigidos na I-016:
- D2: campo ausente no DOM (outra etapa do painel) apagava o valor gravado.
- D3: o cabecalho 'Conta' seguia o tenant selecionado antes, nao o do trabalho aberto.

A logica vive em tools/studio/ui-sync.js e e exercitada por `node`, sem navegador.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import unittest

ROOT = os.path.realpath(os.path.join(os.path.dirname(__file__), '..', '..'))
MODULE = os.path.join(ROOT, 'tools', 'studio', 'ui-sync.js')
NODE = shutil.which('node')


@unittest.skipUnless(NODE, 'node indisponivel para exercitar ui-sync.js')
class UiSyncModuleTest(unittest.TestCase):
    def _run(self, script: str):
        code = 'const m = require(' + json.dumps(MODULE) + ');\n' + script
        res = subprocess.run(
            [NODE, '-e', code], capture_output=True, text=True, encoding='utf-8', timeout=30,
        )
        self.assertEqual(res.returncode, 0, res.stderr)
        return json.loads(res.stdout)

    def test_campo_ausente_preserva_a_ideia(self):
        out = self._run(
            "const pl = {ideaText: 'texto salvo'};\n"
            "const touched = m.applyText(pl, 'ideaText', null, false);\n"
            "console.log(JSON.stringify({touched, ideaText: pl.ideaText}));\n"
        )
        self.assertFalse(out['touched'])
        self.assertEqual(out['ideaText'], 'texto salvo')

    def test_campo_presente_atualiza_e_respeita_trim(self):
        out = self._run(
            "const pl = {ideaText: 'antigo'};\n"
            "const touched = m.applyText(pl, 'ideaText', {value: '  novo  '}, true);\n"
            "console.log(JSON.stringify({touched, ideaText: pl.ideaText}));\n"
        )
        self.assertTrue(out['touched'])
        self.assertEqual(out['ideaText'], 'novo')

    def test_briefing_so_muda_os_campos_que_existem(self):
        out = self._run(
            "const brief = {objective: 'objetivo salvo', cta: 'cta salvo'};\n"
            "const fields = [['objective', '#p-b-objective', true], ['cta', '#p-b-cta', true]];\n"
            "const read = (sel) => (sel === '#p-b-cta' ? {value: '  nova cta  '} : null);\n"
            "const touched = m.applyFields(brief, fields, read);\n"
            "console.log(JSON.stringify({touched, brief}));\n"
        )
        self.assertTrue(out['touched'])
        self.assertEqual(out['brief']['objective'], 'objetivo salvo')
        self.assertEqual(out['brief']['cta'], 'nova cta')

    def test_sem_nenhum_campo_nao_marca_alteracao(self):
        out = self._run(
            "const brief = {objective: 'mantido'};\n"
            "const touched = m.applyFields(brief, [['objective', '#p-b-objective', true]], () => null);\n"
            "console.log(JSON.stringify({touched, brief}));\n"
        )
        self.assertFalse(out['touched'])
        self.assertEqual(out['brief']['objective'], 'mantido')

    def test_sincroniza_so_com_dom_hidratado(self):
        out = self._run(
            "const planning = {ideaText: 'x'};\n"
            "console.log(JSON.stringify({"
            "hidratado: m.canSyncFields({hydrated: true, planning}),"
            "semPlanning: m.canSyncFields({hydrated: true, planning: null}),"
            "semHidratacao: m.canSyncFields({hydrated: false, planning}),"
            "vazio: m.canSyncFields(null)}));\n"
        )
        self.assertTrue(out['hidratado'])
        self.assertFalse(out['semPlanning'])
        self.assertFalse(out['semHidratacao'])
        self.assertFalse(out['vazio'])

    def test_cabecalho_usa_o_tenant_do_trabalho_quando_listado(self):
        out = self._run(
            "console.log(JSON.stringify({"
            "hit: m.pickHeaderTenant(['clinica-vital', 'marca-salao'], 'marca-salao'),"
            "miss: m.pickHeaderTenant(['clinica-vital'], 'marca-salao'),"
            "empty: m.pickHeaderTenant([], 'marca-salao'),"
            "none: m.pickHeaderTenant(['marca-salao'], '')}));\n"
        )
        self.assertEqual(out['hit'], 'marca-salao')
        self.assertIsNone(out['miss'])
        self.assertIsNone(out['empty'])
        self.assertIsNone(out['none'])


class UiSyncWiringTest(unittest.TestCase):
    """Garante que o painel realmente usa a logica testada (nao so a biblioteca)."""

    def _read(self, rel):
        with open(os.path.join(ROOT, rel), encoding='utf-8') as fh:
            return fh.read()

    def test_index_carrega_ui_sync_antes_do_app(self):
        html = self._read(os.path.join('tools', 'studio', 'index.html'))
        self.assertLess(html.index('/static/ui-sync.js'), html.index('/static/app.js'))

    def test_planning_nao_grava_campo_ausente(self):
        src = self._read(os.path.join('tools', 'studio', 'planning.js'))
        self.assertIn('studioUiSync', src)
        self.assertIn('planningDomHydrated', src)
        self.assertIn('canSyncFields(state)', src)
        self.assertIn("toast('Aguarde o planejamento carregar antes de salvar.')", src)
        self.assertIn('planningOverview.work.id !== currentWork.id', src)
        self.assertNotIn("pl.ideaText = $('#p-idea-text')?.value || ''", src)

    def test_app_sincroniza_o_tenant_ao_abrir_trabalho(self):
        src = self._read(os.path.join('tools', 'studio', 'app.js'))
        self.assertIn('function syncHeaderTenant(work, attempt)', src)
        self.assertIn("getElementById('studio-tenant-select')", src)
        self.assertIn('syncHeaderTenant(currentWork);', src)


if __name__ == '__main__':
    unittest.main()
