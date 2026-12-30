"""Extract dated quarter metrics and aggregate public pageviews; no label imputation."""
from pathlib import Path
import json,re,hashlib
from datetime import datetime,timezone
from urllib.parse import quote
from lxml import html
import pandas as pd
from src.acquire import ROOT, RAW
P=ROOT/'data/processed'
def cells(tr):
    return [x for c in tr.xpath('./td|./th') if (x:=' '.join(c.text_content().split())) and x not in ('$','%')]
def number(s):
    s=s.replace(',','').replace('(','-').replace(')','').replace('−','-')
    try:return float(s)
    except ValueError:return float('nan')
def summary_rows(body):
    d=html.fromstring(body)
    for table in d.xpath('//table'):
        rows=[cells(tr) for tr in table.xpath('./tbody/tr|./tr')]
        if any(sum(bool(re.search(r"Q[1-4]\s*['’‘]\s*\d{2}",v)) for v in r)>=5 and 'Forecast' in ' '.join(r) for r in rows):
            return rows
    raise ValueError('No summary table')
def prepare():
    f=pd.read_csv(ROOT/'data/metadata/filings.csv'); quarterly=[]; quotes=[]
    for _,r in f.iterrows():
        body=(RAW/r.filename).read_bytes(); assert hashlib.sha256(body).hexdigest()==r.sha256
        try: rows=summary_rows(body)
        except ValueError:
            print('Excluded non-quarterly 8-K:',r.disclosure_date,r.source); continue
        head=next(row for row in rows if sum(bool(re.search(r"Q[1-4]\s*['’‘]\s*\d{2}",v)) for v in row)>=5)
        labels=[v for v in head if re.search(r"Q[1-4]\s*['’‘]\s*\d{2}",v)]
        q,y=re.search(r"Q([1-4])\s*['’‘]\s*(\d{2})",labels[-2]).groups(); quarter=f'20{y}Q{q}'
        pos=len(labels)-2
        memb=next((row for row in rows if row and row[0].lower() in ['paid memberships','global streaming paid memberships']),None)
        rev=next(row for row in rows if row and row[0].lower()=='revenue')
        op=next((row for row in rows if row and row[0].lower()=='operating income'),None)
        membership=number(memb[pos+1]) if memb and len(memb)>pos+1 else float('nan')
        revactual=number(rev[pos+1]) if quarter>='2017Q1' else float('nan')
        operating=number(op[pos+1]) if op and len(op)>pos+1 and quarter>='2017Q1' else float('nan')
        forecast=number(memb[-1]) if memb and len(memb)==len(labels)+1 else float('nan')
        # actual column always penultimate header. No current quarter borrowing from future letters.
        quarterly.append(dict(company='Netflix',quarter=quarter,period_end=str(pd.Period(quarter,'Q').end_time.date()),disclosure_date=r.disclosure_date,available_date=r.disclosure_date,accepted=r.accepted,members_m=membership,revenue_usd_m=revactual,operating_income_usd_m=operating,next_members_guidance_m=forecast,source=r.source,accession=r.accession,source_hash=r.sha256))
        d=html.fromstring(body)
        for p in d.xpath('//p|//div[not(descendant::div) and not(descendant::p)]'):
            if p.xpath('ancestor::table'):continue
            t=' '.join(p.text_content().split())
            if len(t)>80 and len(t)<2300 and re.search(r'(no longer|discontinu|stop reporting|cease reporting|will not report|beginning with|starting with|reporting format|phasing out)',t,re.I) and re.search(r'(membership|ARM|metric|report|guidance|DVD)',t,re.I):
                quotes.append(dict(disclosure_date=r.disclosure_date,quarter=quarter,source=r.source,text=t,paragraph_sha256=hashlib.sha256(t.encode()).hexdigest()))
    df=pd.DataFrame(quarterly).sort_values('quarter'); assert df.quarter.is_unique
    df.to_csv(P/'corporate.csv',index=False)
    # Pageview API dates are month starts; end-date inclusive. Release lag assumption 7 days, sensitivity 30.
    wiki=[]
    for path in sorted(RAW.glob('wiki_*.json')):
        title=path.stem[5:]
        for row in json.loads(path.read_text())['items']:
            month=pd.Period(row['timestamp'][:6],freq='M')
            url='https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/en.wikipedia.org/all-access/user/'+quote(title)+'/monthly/20150701/20250301'
            wiki.append(dict(article=title,month=str(month),period_end=str(month.end_time.date()),availability_assumed=str((month.end_time+pd.Timedelta(days=7)).date()),views=row['views'],source=url,source_hash=hashlib.sha256(path.read_bytes()).hexdigest(),vintage_status='retrieved snapshot; historical release time assumed'))
    pd.DataFrame(wiki).to_csv(P/'pageviews.csv',index=False)
    pd.DataFrame(quotes).drop_duplicates('paragraph_sha256').to_csv(P/'disclosure_candidates_local.csv',index=False)
    print(df[['quarter','disclosure_date','members_m','revenue_usd_m','next_members_guidance_m']].to_string(index=False));print('quarter rows',len(df),'wiki',len(wiki),'candidates',len(quotes))
if __name__=='__main__':prepare()
