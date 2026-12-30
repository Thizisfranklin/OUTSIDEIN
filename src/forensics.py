"""Small, manually reviewed candidate-level disclosure classification; not full-corpus recall."""
import re,pandas as pd
from src.acquire import ROOT
P=ROOT/'data/processed'; E=ROOT/'experiments'
# Labels independently read from the original 11 candidate paragraphs. Identity uses paragraph hash.
GOLD={
'efb6be645114':(1,'guidance scope / future cessation','Free trial count; membership guidance','Paid-only guidance starts Jan 2019; free trial count ends in 2020.'),
'ee477bc24d4c':(1,'segmentation and guidance','Regional revenue/membership','Four geographic regions start Q4 2019 reporting; forward membership guidance global only.'),
'9409f53c35c8':(1,'cessation','Segment contribution margin and free trials','Domestic/international contribution margins end Jan 2020; free trial reporting ends 2020.'),
'3c5cfafa4f72':(1,'guidance cessation','Paid membership guidance','Q4 2022 report stops next-quarter paid membership guidance; historical membership remains.'),
'a14ea33add0c':(0,'product update','Ads plan','Product features, not KPI disclosure.'),
'b923c533ac5d':(0,'product update','Basic plan','Plan availability change, not KPI reporting.'),
'6eac306d8e56':(0,'product update','Basic plan','Plan retirement, not KPI reporting.'),
'bef37beac0a8':(1,'announced cessation','Quarterly paid membership and ARM','Announcement: regular quarterly paid memberships and ARM end with Q1 2025 earnings.'),
'ed57320cc0d0':(0,'general commentary','Engagement','Discussion of ongoing engagement disclosures without a discrete change in this paragraph.'),
'ab2ac94da83e':(1,'confirmed cessation / frequency','Paid membership, ARM, engagement reports','Reaffirms Q1 2025 cessation; milestones remain; engagement reports aligned with Q2/Q4.'),
'e35cba8c8256':(0,'product update','Advertising platform','Ad serving platform changes, not KPI disclosure.')}
def classify(t):
    keyword=bool(re.search(r'no longer|discontinu|stop reporting|cease reporting|starting with|beginning with|phasing out',t,re.I))
    scoped=bool(re.search(r'(stop reporting|cease reporting|no longer report|stopped providing quarterly paid membership guidance|reporting format|provide guidance.{0,280}but not paid membership)',t,re.I))
    return int(keyword),int(scoped)
def run():
    raw=pd.read_csv(P/'disclosure_candidates_local.csv'); rows=[]
    for _,r in raw.iterrows():
        k=r.paragraph_sha256[:12]
        gold,cat,kpi,summary=GOLD[k]; baseline,scoped=classify(r.text)
        rows.append(dict(company='Netflix',disclosure_date=r.disclosure_date,quarter=r.quarter,kpi=kpi,category=cat,evidence_summary=summary,source=r.source,paragraph_sha256=r.paragraph_sha256,gold=gold,keyword=baseline,scoped=scoped,review_status='manual candidate review',numerical_impact='not identified'))
    d=pd.DataFrame(rows);d.to_csv(P/'metric_forensics.csv',index=False)
    results=[]
    for m in ['keyword','scoped']:
        tp=((d[m]==1)&(d.gold==1)).sum();fp=((d[m]==1)&(d.gold==0)).sum();fn=((d[m]==0)&(d.gold==1)).sum()
        precision=tp/(tp+fp);recall=tp/(tp+fn)
        results.append(dict(model=m,n=len(d),tp=tp,fp=fp,fn=fn,precision=precision,recall=recall,f1=2*precision*recall/(precision+recall)))
    pd.DataFrame(results).to_csv(E/'forensics_metrics.csv',index=False); print(pd.DataFrame(results))
if __name__=='__main__':run()
