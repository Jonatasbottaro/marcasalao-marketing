"""Regressao 06E: barra de trabalho ativo nao pode inflar por heranca de label.

O seletor global `label { display:flex; flex-direction:column }` alcanca as
labels da barra. Quando `.work-renderer-toggle` nao declarava
`flex-direction: row`, o `flex-basis: 220px` do select virava ALTURA de 220px
(barra com 266px de altura, conteudo empurrado ~250px abaixo da dobra).
"""

import os
import re
import unittest

ROOT = os.path.realpath(os.path.join(os.path.dirname(__file__), '..', '..'))
CSS_PATH = os.path.join(ROOT, 'tools', 'studio', 'style.css')
HTML_PATH = os.path.join(ROOT, 'tools', 'studio', 'index.html')


def _rule(css, selector):
    """Devolve o corpo da ultima regra simples cujo seletor e exatamente `selector`."""
    bodies = []
    for match in re.finditer(r'([^{}]+)\{([^{}]*)\}', css):
        if match.group(1).strip() == selector:
            bodies.append(match.group(2))
    return bodies[-1] if bodies else None


class StudioHeaderLayout06ETest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open(CSS_PATH, encoding='utf-8') as fh:
            cls.css = re.sub(r'/\*.*?\*/', '', fh.read(), flags=re.S)
        with open(HTML_PATH, encoding='utf-8') as fh:
            cls.html = fh.read()

    def test_label_global_e_coluna(self):
        body = _rule(self.css, 'label')
        self.assertIsNotNone(body)
        self.assertIn('flex-direction: column', body)

    def test_renderer_toggle_e_linha(self):
        body = _rule(self.css, '.work-renderer-toggle')
        self.assertIsNotNone(body)
        self.assertIn('flex-direction: row', body)
        self.assertIn('display: flex', body)

    def test_native_project_toggle_e_linha(self):
        body = _rule(self.css, '.work-native-project-toggle')
        self.assertIsNotNone(body)
        self.assertIn('flex-direction: row', body)

    def test_renderer_select_nao_estica_na_base(self):
        body = _rule(self.css, '.renderer-select')
        self.assertIsNotNone(body)
        self.assertNotRegex(body, r'flex:\s*1\s+1\s+220px')
        self.assertRegex(body, r'flex:\s*0\s+1\s+220px')

    def test_hidden_vence_display_da_barra_e_do_badge(self):
        bar = _rule(self.css, '.work-bar[hidden]')
        self.assertIsNotNone(bar)
        self.assertIn('display: none', bar)
        badge = _rule(self.css, '.badge[hidden]')
        self.assertIsNotNone(badge)
        self.assertIn('display: none', badge)

    def test_marcacao_da_barra_existe(self):
        for marker in ('id="active-work-bar"', 'class="work-renderer-toggle"',
                       'id="work-renderer-select"', 'id="work-native-project-wrap"'):
            self.assertIn(marker, self.html)


if __name__ == '__main__':
    unittest.main()
