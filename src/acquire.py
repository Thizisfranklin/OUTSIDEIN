"""Public source acquisition. Respect SEC's fair access limit; cache each response."""
from pathlib import Path
import urllib.request, json, time, os, hashlib, threading
from concurrent.futures import ThreadPoolExecutor
LOCK=threading.Lock(); LAST=0.0
from urllib.parse import urljoin, quote
from lxml import html
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]; RAW=ROOT/'data/raw'; RAW.mkdir(parents=True,exist_ok=True)
CONTACT=os.environ.get('SEC_USER_AGENT')
def fetch(url,name):
    path=RAW/name
    if path.exists(): return path.read_bytes()
    if not CONTACT: raise RuntimeError('Set SEC_USER_AGENT to your project name and actual contact email before acquiring public inputs.')
    req=urllib.request.Request(url,headers={'User-Agent':CONTACT,'Accept':'*/*'})
    global LAST
    for i in range(3):
        try:
            with LOCK:
                time.sleep(max(0,.23-(time.monotonic()-LAST))); LAST=time.monotonic()
            with urllib.request.urlopen(req,timeout=20) as r: body=r.read()
            path.write_bytes(body); time.sleep(.24); return body
        except Exception:
            if i==2: raise
            time.sleep(2**i)
def subrows(d):
    return pd.DataFrame({k:v for k,v in d.items() if isinstance(v,list)})
def acquire():
    for title in ['Netflix','Streaming_media','Spotify','Wikipedia']:
        url='https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/en.wikipedia.org/all-access/user/'+quote(title)+'/monthly/20150701/20250301'
        data=json.loads(fetch(url,'wiki_'+title+'.json'))
        print(title,len(data['items']),flush=True)
    submissions=json.loads(fetch('https://data.sec.gov/submissions/CIK0001065280.json','sec_submissions.json'))
    frames=[subrows(submissions['filings']['recent'])]
    for f in submissions['filings']['files'][:2]:
        frames.append(subrows(json.loads(fetch('https://data.sec.gov/submissions/'+f['name'],f['name']))))
    f=pd.concat(frames,ignore_index=True); f=f[(f.form=='8-K') & f['items'].str.contains('2.02',na=False) & f.filingDate.between('2016-04-01','2025-04-30')].sort_values('filingDate')
    rows=[]
    def process(r):
        acc=r.accessionNumber.replace('-',''); base=f'https://www.sec.gov/Archives/edgar/data/1065280/{acc}/'
        primary=base+r.primaryDocument
        try:
            p=fetch(primary,acc+'_8k.htm'); doc=html.fromstring(p)
            candidates=[]
            for a in doc.xpath('//a[@href]'):
                txt=' '.join(a.text_content().split()).lower(); h=a.get('href')
                if (('99.1' in txt or '99.01' in txt or 'letter to shareholders' in txt or 'ex991' in h.lower() or 'ex99-1' in h.lower()) and '.htm' in h.lower()):
                    candidates.append(urljoin(primary,h))
            candidates=list(dict.fromkeys(candidates))
            if not candidates:
                ix=base+'index.json'; files=json.loads(fetch(ix,acc+'_index.json'))['directory']['item']
                candidates=[base+x['name'] for x in files if ('ex99' in x['name'].lower() or 'exhibit99' in x['name'].lower()) and x['name'].endswith(('.htm','.html'))]
            if not candidates: raise ValueError('no 99.1 exhibit candidate')
            url=candidates[0]; body=fetch(url,acc+'_letter.htm')
            print(r.filingDate,url,len(body),flush=True)
            return dict(accession=r.accessionNumber,disclosure_date=r.filingDate,accepted=r.acceptanceDateTime,source=url,filename=acc+'_letter.htm',sha256=hashlib.sha256(body).hexdigest())
        except Exception as e: print('ERROR',r.filingDate,str(e),flush=True)
    with ThreadPoolExecutor(max_workers=5) as pool:
        for row in pool.map(process,[r for _,r in f.iterrows()]):
            if row: rows.append(row); pd.DataFrame(rows).to_csv(ROOT/'data/metadata/filings.csv',index=False)

if __name__=='__main__':acquire()
