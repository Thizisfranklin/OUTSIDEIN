"""Read-only API with actuals omitted unless explicit reveal."""
from fastapi import FastAPI,HTTPException
from fastapi.responses import FileResponse
import sqlite3
from src.acquire import ROOT
app=FastAPI(title="OutsideIn Research Replay")
DB=ROOT/'data/processed/outsidein.sqlite'
@app.get('/')
def index():return FileResponse(ROOT/'frontend/replay.html')
@app.get('/api/replay')
def replay(quarter:str='2024Q4',h:int=1,lag:int=7,reveal:bool=False):
    with sqlite3.connect(DB) as db:
        db.row_factory=sqlite3.Row
        result=[dict(r) for r in db.execute('SELECT * FROM forecasts WHERE quarter=? AND h=? AND alt_lag_days=?',(quarter,h,lag))]
    if not result:raise HTTPException(404,'Scenario unavailable')
    if not reveal:
        for r in result:
            for k in ('actual_m','actual_change','error','abs_error','source','disclosure_date'): r.pop(k,None)
    return result
