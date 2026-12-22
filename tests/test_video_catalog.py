import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class VideoCatalog(unittest.TestCase):
    def recommend(self, query, *args):
        return subprocess.check_output([sys.executable, str(ROOT / 'scripts/recommend.py'),
                                        query, *args], text=True)

    def test_cpu(self):
        self.assertIn('wan22-ti2v-5b', self.recommend('wan22-ti2v-5b'))
        self.assertNotIn('wan22-ti2v-5b', self.recommend('wan22-ti2v-5b', '--cpu-only'))
        self.assertIn('1. libass ', self.recommend('ترجمة عربية', '--cpu-only'))

    def test_index_and_links(self):
        tiny = (ROOT / 'catalog/TINY_INDEX.md').read_text()
        for item in json.loads((ROOT / 'registry/capabilities.json').read_text())['capabilities']:
            card = ROOT / 'catalog/cards' / (item['id'] + '.md')
            self.assertTrue(card.is_file())
            self.assertIn(str(card.relative_to(ROOT)), tiny)
            for domain in item['domains']:
                rank = ROOT / 'domains' / domain / 'RANKING.md'
                self.assertIn('../../catalog/cards/' + card.name, rank.read_text())
