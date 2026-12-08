"""Guardas de interface da primeira jornada HyperFrames (HF-FIRST-01).

Cobre tres correcoes verificadas em navegador real:

1. O card de entrega nao oferece "Baixar SRT" quando o manifesto VIDEO CLEAN
   nao declara artefato `srt` (o link antigo respondia 404).
2. O card de peca da revisao nao oferece "Inspecionar legendas (.srt)" sem
   artefato `srt` no manifesto.
3. A tabela de trabalhos expoe a coluna HyperFrames (entregas do motor
   principal apareciam como "sem entrega" em todas as colunas).
"""
import os
import unittest


REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))


def _read(*parts):
    with open(os.path.join(REPO_ROOT, *parts), encoding='utf-8') as handle:
        return handle.read()


class StudioHyperFramesUiTest(unittest.TestCase):
    def test_delivery_card_srt_link_requires_manifest_artifact(self):
        app = _read('tools', 'studio', 'app.js')
        self.assertIn("const artifacts = (prof.manifest && prof.manifest.artifacts) || valid.artifacts || {};", app)
        self.assertIn(
            "artifacts.srt ? el('a', { href: base + '&kind=srt', download: '', text: 'Baixar SRT' }) : null,",
            app,
        )
        self.assertNotIn(
            "      el('a', { href: base + '&kind=srt', download: '', text: 'Baixar SRT' }),\n",
            app,
        )

    def test_review_piece_srt_inspector_requires_manifest_artifact(self):
        app = _read('tools', 'studio', 'app.js')
        self.assertIn(
            "p.artifacts.srt ? el('button', { class: 'secondary', text: 'Inspecionar legendas (.srt)'",
            app,
        )

    def test_legacy_works_table_exposes_hyperframes_column(self):
        html = _read('tools', 'studio', 'index.html')
        app = _read('tools', 'studio', 'app.js')
        self.assertIn('<th>HyperFrames</th>', html)
        self.assertIn("el('td', {}, mk(s.hyperframesValidCount, s.hyperframesLastStatus)),", app)
        self.assertIn("colspan: '10'", app)

    def test_astryx_works_table_exposes_hyperframes_column(self):
        jsx = _read('tools', 'studio', 'frontend', 'src', 'components', 'WorksAndProjectsTab.jsx')
        self.assertIn("header: 'HyperFrames'", jsx)
        self.assertIn('w.summary?.hyperframesValidCount', jsx)
        self.assertIn('w.summary?.hyperframesLastStatus', jsx)


if __name__ == '__main__':
    unittest.main()
