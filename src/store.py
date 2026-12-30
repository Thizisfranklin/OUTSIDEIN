"""Build portable SQLite analytical database and replay delivery."""
import sqlite3,json
from pathlib import Path
import pandas as pd
from src.acquire import ROOT
P=ROOT/'data/processed'; E=ROOT/'experiments'
def build():
    with sqlite3.connect(P/'outsidein.sqlite') as db:
        for name,path in {'corporate':P/'corporate.csv','pageviews':P/'pageviews.csv','features':P/'features.csv','forensics':P/'metric_forensics.csv','forecasts':E/'forecasts.csv','metrics':E/'metrics.csv','revenue_forecasts':E/'revenue_forecasts.csv','revenue_metrics':E/'revenue_metrics.csv'}.items():
            pd.read_csv(path).to_sql(name,db,index=False,if_exists='replace')
        db.executescript((ROOT/'sql/schema.sql').read_text())
    data={}
    for name,path in {'forecasts':E/'forecasts.csv','metrics':E/'metrics.csv','corporate':P/'corporate.csv','forensics':P/'metric_forensics.csv','revenue':E/'revenue_metrics.csv'}.items():
        data[name]=json.loads(pd.read_csv(path).to_json(orient='records'))
    payload=json.dumps(data,separators=(',',':')).replace('</','<\\/')
    (ROOT/'frontend/replay.html').write_text((ROOT/'frontend/template.html').read_text().replace('/* DATA_PLACEHOLDER */',payload))
if __name__=='__main__':build()
