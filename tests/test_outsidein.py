import unittest,sqlite3,math
import pandas as pd,numpy as np
from src.model import read_data,feature_matrix,run_blackout,summarize,ROOT
from api.main import replay
class TestEvidence(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.c,cls.w=read_data();cls.p=pd.read_csv(ROOT/'experiments/forecasts.csv')
    def test_periods_and_missing_label(self):
        self.assertEqual(len(self.c),37);self.assertEqual(self.c.members_m.notna().sum(),36)
        self.assertTrue(pd.isna(self.c.iloc[-1].members_m))
        self.assertEqual(self.c.quarter.nunique(),37)
    def test_reference_values(self):
        a=self.c.set_index('quarter');self.assertAlmostEqual(a.loc['2024Q4','members_m'],301.63);self.assertAlmostEqual(a.loc['2024Q4','revenue_usd_m'],10247)
        self.assertAlmostEqual(a.loc['2022Q1','members_m'],221.64);self.assertTrue(pd.isna(a.loc['2023Q1','next_members_guidance_m']))
    def test_pageviews(self):
        self.assertFalse(self.w.duplicated(['article','month']).any());self.assertTrue((self.w.views>0).all());self.assertEqual(len(self.w),468)
    def test_cutoffs(self):
        for h in (1,2,4):
            for lag in (7,30):
                f=feature_matrix(self.c,self.w,h,lag)
                self.assertTrue((f.cutoff<f.disclosure_date).all());self.assertTrue((f.anchor_disclosure<f.cutoff).all())
                self.assertTrue((f.last_proxy_assumed_available<=f.cutoff).all());self.assertTrue((f.i-f.anchor_i==h).all())
                self.assertTrue((f.months_used.between(0,3 if lag==7 else 2)).all())
                self.assertTrue((f.loc[f.quarter>='2017Q1','months_used']==(3 if lag==7 else 2)).all())
    def test_hidden_outcomes_do_not_influence_forecast(self):
        c=self.c.copy(); idx=c.index[c.quarter=='2024Q4'][0]
        original, _=run_blackout(c,self.w,4)
        c.loc[idx-3:idx,'members_m']+=1000
        mutated,_=run_blackout(c,self.w,4)
        a=original.query("quarter=='2024Q4' and model=='alt_ridge'").iloc[0]
        b=mutated.query("quarter=='2024Q4' and model=='alt_ridge'").iloc[0]
        self.assertAlmostEqual(a.pred_m,b.pred_m);self.assertAlmostEqual(a.lo_m,b.lo_m)
    def test_no_target_values_for_unverified(self):
        g=self.p.query("quarter=='2025Q1'")
        self.assertTrue(g.actual_m.isna().all());self.assertTrue(g.error.isna().all())
    def test_calibration_and_metrics(self):
        p=self.p.query("h==1 and alt_lag_days==7 and phase=='final' and model=='alt_ridge'")
        self.assertEqual(len(p),8);self.assertAlmostEqual(p.abs_error.mean(),4.4412237,places=5)
        self.assertTrue((p.lo_m<=p.pred_m).all());self.assertTrue((p.hi_m>=p.pred_m).all())
        self.assertEqual(((p.actual_m>=p.lo_m)&(p.actual_m<=p.hi_m)).sum(),5)
    def test_database_and_reveal(self):
        with sqlite3.connect(ROOT/'data/processed/outsidein.sqlite') as db:
            self.assertEqual(db.execute('select count(*) from corporate').fetchone()[0],37)
            self.assertEqual(db.execute("select count(*) from final_metrics where h=1 and lag_days=7").fetchone()[0],7)
        before=replay('2024Q4',1,7,False);after=replay('2024Q4',1,7,True)
        self.assertNotIn('actual_m',before[0]);self.assertAlmostEqual(after[0]['actual_m'],301.63)
    def test_forensics_gold(self):
        d=pd.read_csv(ROOT/'data/processed/metric_forensics.csv');self.assertEqual(len(d),11);self.assertEqual(d.gold.sum(),6)
        self.assertFalse(d.paragraph_sha256.duplicated().any())
if __name__=='__main__':unittest.main()
