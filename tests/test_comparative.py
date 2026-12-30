import unittest,json
from pathlib import Path
import pandas as pd
R=Path(__file__).resolve().parents[1]
class TestComparative(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d=json.loads((R/'experiments/comparative_results.json').read_text())
    def test_blinded_meta(self):
        x=self.d['meta'];self.assertEqual(len(x['test']),4)
        self.assertEqual(x['test'][0]['quarter'],'2023Q1')
        self.assertIsNone(x['post']['actual']);self.assertEqual(x['metrics'][0]['mae_m'],75)
        self.assertAlmostEqual(x['metrics'][2]['mae_m'],45.487804878)
    def test_roblox_dates(self):
        x=self.d['roblox'];self.assertEqual([r['lead_days'] for r in x['monthly']],[84,56,23])
        self.assertEqual(x['actual'],773.8);self.assertEqual(x['sum_high'],773)
    def test_identities(self):
        for x in self.d['growth']['decomposition']:
            self.assertAlmostEqual(x['paid_log_pts'],x['audience_log_pts']+x['share_log_pts'],places=7)
        m=self.d['growth']['marketplace'];self.assertAlmostEqual(m['total'],m['orders']+m['gov_per_order']+m['revenue_per_gov'])
    def test_source_links(self):
        for p in (R/'data/comparative').glob('*.csv'):
            x=pd.read_csv(p);self.assertTrue(x.source_url.str.startswith('https://').all(),p.name)
    def test_vintage_overlap(self):
        self.assertEqual(self.d['airbnb']['overlap']['delta_rounded_m'],0)
