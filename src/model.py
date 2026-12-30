"""Leakage-aware offline replay and fixed univariate-company models."""
from pathlib import Path
import numpy as np, pandas as pd
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import Ridge
ROOT=Path(__file__).resolve().parents[1]; P=ROOT/'data/processed'; E=ROOT/'experiments'
FEATURES=['prev_change','lag_rev_yoy','season_sin','season_cos']
ALT=['netflix_yoy','streaming_yoy']; CONTROL=['wikipedia_yoy','spotify_yoy']
MODELS=['persistence','previous_change','seasonal','historical_median','history_ridge','alt_ridge','control_ridge']
def read_data():
    c=pd.read_csv(P/'corporate.csv',parse_dates=['period_end','disclosure_date','available_date']).sort_values('quarter').reset_index(drop=True)
    w=pd.read_csv(P/'pageviews.csv',parse_dates=['period_end'])
    return c,w
def feature_matrix(c,w,h=1,lag_days=7):
    """A scenario row contains its own historic cutoff and blackout anchor."""
    rows=[]
    article={'Netflix':'netflix_yoy','Streaming_media':'streaming_yoy','Wikipedia':'wikipedia_yoy','Spotify':'spotify_yoy'}
    for i,r in c.iterrows():
        a=i-h
        if a<0:continue
        anchor=c.iloc[a]; cutoff=r.period_end+pd.Timedelta(days=10)
        if anchor.available_date>=cutoff or cutoff>=r.available_date:continue
        prev=c.iloc[a-h] if a>=h else None
        prev_change=anchor.members_m-prev.members_m if prev is not None else np.nan
        lag_rev=(anchor.revenue_usd_m/c.iloc[a-4].revenue_usd_m-1)*100 if a>=4 else np.nan
        q=int(r.quarter[-1]); d=dict(i=i,anchor_i=a,quarter=r.quarter,cutoff=str(cutoff.date()),anchor_quarter=anchor.quarter,anchor_disclosure=str(anchor.available_date.date()),anchor_m=anchor.members_m,actual_m=r.members_m,actual_change=r.members_m-anchor.members_m,disclosure_date=str(r.available_date.date()),prev_change=prev_change,lag_rev_yoy=lag_rev,season_sin=np.sin(2*np.pi*q/4),season_cos=np.cos(2*np.pi*q/4),next_guidance=anchor.next_members_guidance_m if h==1 else np.nan,source=r.source,anchor_source=anchor.source,alt_lag_days=lag_days,h=h)
        # Current quarter only: compare exactly matching observed months a year earlier.
        months=pd.period_range(r.period_end.to_period('Q').start_time,r.period_end,freq='M')
        d['months_used']=0; d['last_proxy_assumed_available']=''
        for title,key in article.items():
            v=w[w.article.eq(title)].copy(); v['avail']=v.period_end+pd.Timedelta(days=lag_days); v=v[v.avail<=cutoff].set_index('month')
            current=[str(m) for m in months if str(m) in v.index and str(m-12) in v.index]
            prior=[str(pd.Period(m,'M')-12) for m in current]
            d[key]=np.log(v.loc[current,'views'].sum()/v.loc[prior,'views'].sum()) if current and v.loc[prior,'views'].sum()>0 else np.nan
            if title=='Netflix':
                d['months_used']=len(current); d['last_proxy_assumed_available']=str(v.loc[current,'avail'].max().date()) if current else ''
                d['netflix_views']=int(v.loc[current,'views'].sum()) if current else np.nan
                d['netflix_spike_fraction']=float(v.loc[current,'views'].max()/v.loc[current,'views'].sum()) if current else np.nan
        if i>=h+4 and i-4<=a:d['seasonal_change']=c.iloc[i-4].members_m-c.iloc[i-h-4].members_m
        else:d['seasonal_change']=np.nan
        rows.append(d)
    return pd.DataFrame(rows)
def ridge(train,row,cols,y='actual_change',minimum=8):
    train=train.dropna(subset=cols+[y])
    if len(train)<minimum or row[cols].isna().any():return np.nan,len(train)
    estimator=make_pipeline(StandardScaler(),Ridge(alpha=10.0))
    estimator.fit(train[cols],train[y])
    return float(estimator.predict(pd.DataFrame([row[cols].to_dict()]))[0]),len(train)
def run_blackout(c,w,h,lag_days=7):
    f=feature_matrix(c,w,h,lag_days)
    preds=[]
    for _,r in f.iterrows():
        if pd.isna(r.anchor_m):continue
        # strict filtration: a concealed KPI never enters the fit, even if historically released.
        tr=f[(f.i<=r.anchor_i)&(f.disclosure_date<r.cutoff)&f.actual_change.notna()]
        values={'persistence':(0.,len(tr)),'previous_change':(r.prev_change,len(tr)),'seasonal':(r.seasonal_change,len(tr)),'historical_median':(tr.actual_change.median(),len(tr))}
        for model,cols in [('history_ridge',FEATURES),('alt_ridge',FEATURES+ALT),('control_ridge',FEATURES+CONTROL),('netflix_only',FEATURES+[ALT[0]]),('industry_only',FEATURES+[ALT[1]])]:
            values[model]=ridge(tr,r,cols)
        if pd.notna(r.next_guidance):values['management_guidance']=(r.next_guidance-r.anchor_m,0)
        out_of_range=any(pd.notna(r[x]) and len(tr[x].dropna())>=8 and (r[x]<tr[x].min() or r[x]>tr[x].max()) for x in ALT)
        for model,(delta,n) in values.items():
            if pd.isna(delta):continue
            est=r.anchor_m+delta
            past=[p for p in preds if p['model']==model and p['i']<=r.anchor_i and p['disclosure_date']<r.cutoff and pd.notna(p['abs_error'])]
            errors=np.array([p['abs_error'] for p in past])
            width=float(np.quantile(errors,.8,method='higher')) if len(errors)>=5 else np.nan
            err=est-r.actual_m
            decay=len(errors)>=8 and float(np.mean(errors[-4:]))>2*float(np.mean(errors[:-4]))
            preds.append({**r.to_dict(),'model':model,'train_n':n,'pred_m':est,'pred_change':delta,'error':err,'abs_error':abs(err),'lo_m':est-width,'hi_m':est+width,'calibration_n':len(errors),'range_flag':bool(out_of_range and model=='alt_ridge'),'error_flag':bool(decay),'uncertainty_status':'insufficient calibration' if pd.isna(width) else ('review / withhold if material' if (decay or (out_of_range and model=='alt_ridge') or width>5) else 'review normally'),'phase':'final' if '2023Q1'<=r.quarter<='2024Q4' else ('unverified' if pd.isna(r.actual_m) else 'development')})
    return pd.DataFrame(preds),f
def summarize(p):
    rows=[]
    for (h,lag,phase),g in p[p.actual_m.notna()].groupby(['h','alt_lag_days','phase']):
        # Match periods across all primary models (exclude separately available guidance).
        keep=g.groupby('quarter').model.apply(lambda x:set(MODELS)<=set(x))
        g=g[g.quarter.isin(keep[keep].index)]
        if g.empty:continue
        base=g[g.model=='persistence'].abs_error.mean()
        for model,d in g.groupby('model'):
            if model not in MODELS:continue
            valid=d.lo_m.notna()
            rows.append(dict(h=h,lag_days=lag,phase=phase,model=model,n=len(d),MAE_m=d.abs_error.mean(),RMSE_m=np.sqrt(np.mean(d.error**2)),bias_m=d.error.mean(),relative_MAE=d.abs_error.mean()/base if base else np.nan,direction_accuracy=np.mean(np.sign(d.pred_change)==np.sign(d.actual_change)),interval_n=int(valid.sum()),coverage=np.mean((d.loc[valid,'actual_m']>=d.loc[valid,'lo_m'])&(d.loc[valid,'actual_m']<=d.loc[valid,'hi_m'])) if valid.any() else np.nan,mean_interval_width_m=(d.hi_m-d.lo_m).mean()))
    return pd.DataFrame(rows)
def revenue_forecast(c,f,p):
    """At current quarter cutoff, forecast following quarter revenue YoY, not current actual."""
    current=p[(p.model=='alt_ridge')&(p.h==1)&(p.alt_lag_days==7)].set_index('i')
    fs=[]
    for _,r in f.iterrows():
        i=int(r.i)
        if i not in current.index or i+1>=len(c) or i<3:continue
        future=c.iloc[i+1]; prev_year=c.iloc[i-3]
        y=(future.revenue_usd_m/prev_year.revenue_usd_m-1)*100
        fs.append(dict(i=i,quarter=future.quarter,origin_quarter=r.quarter,cutoff=r.cutoff,target_available=str(future.available_date.date()),y=y,lag_rev_yoy=r.lag_rev_yoy,season_sin=np.sin(2*np.pi*int(future.quarter[-1])/4),season_cos=np.cos(2*np.pi*int(future.quarter[-1])/4),netflix_yoy=r.netflix_yoy,streaming_yoy=r.streaming_yoy,pred_members_change=current.loc[i,'pred_change']))
    d=pd.DataFrame(fs); outs=[]
    basecols=['lag_rev_yoy','season_sin','season_cos']
    for _,r in d.iterrows():
        tr=d[(d.target_available<r.cutoff)&(d.i<r.i)]
        models={'lag_revenue_growth':(r.lag_rev_yoy,len(tr))}
        for model,cols in [('financial_ridge',basecols),('alt_revenue_ridge',basecols+ALT),('reconstructed_kpi_ridge',basecols+ALT+['pred_members_change'])]:
            models[model]=ridge(tr,r,cols,'y',6)
        for model,(estimate,n) in models.items():
            if not pd.isna(estimate) and not pd.isna(r.y):
                outs.append({**r.to_dict(),'model':model,'forecast_pct':estimate,'error_pp':estimate-r.y,'train_n':n,'phase':'final' if '2023Q1'<=r.quarter<='2024Q4' else ('post_holdout' if r.quarter>'2024Q4' else 'development')})
    z=pd.DataFrame(outs); summaries=[]
    for phase,g in z.groupby('phase'):
        match=g.groupby('quarter').model.nunique();g=g[g.quarter.isin(match[match==4].index)]
        for model,d in g.groupby('model'):
            summaries.append(dict(phase=phase,model=model,n=len(d),MAE_pp=d.error_pp.abs().mean(),RMSE_pp=np.sqrt((d.error_pp**2).mean())))
    return z,pd.DataFrame(summaries)
def execute():
    c,w=read_data(); allp=[]; allf=[]
    for h in (1,2,4):
        for lag in (7,30):
            p,f=run_blackout(c,w,h,lag);allp.append(p);allf.append(f)
    p=pd.concat(allp,ignore_index=True); f=pd.concat(allf,ignore_index=True)
    p.to_csv(E/'forecasts.csv',index=False); f.to_csv(P/'features.csv',index=False)
    s=summarize(p);s.to_csv(E/'metrics.csv',index=False)
    z,rev=revenue_forecast(c,allf[0],p);z.to_csv(E/'revenue_forecasts.csv',index=False); rev.to_csv(E/'revenue_metrics.csv',index=False)
    g=p[(p.h==1)&(p.alt_lag_days==7)&(p.phase=='final')].pivot(index='quarter',columns='model',values='abs_error').dropna(subset=['alt_ridge','history_ridge'])
    d=(g.alt_ridge-g.history_ridge).values; rng=np.random.default_rng(19)
    # exploratory block bootstrap of paired loss difference; circular blocks of 2
    blocks=np.array([d[[i,(i+1)%len(d)]] for i in range(len(d))])
    samples=np.array([blocks[rng.integers(len(d),size=int(np.ceil(len(d)/2)))].ravel()[:len(d)].mean() for _ in range(5000)])
    pd.DataFrame([{'n':len(d),'MAE_difference_alt_minus_history_m':d.mean(),'exploratory_block_bootstrap_lo':np.quantile(samples,.025),'exploratory_block_bootstrap_hi':np.quantile(samples,.975)}]).to_csv(E/'paired_bootstrap.csv',index=False)
    print(s[(s.h==1)&(s.lag_days==7)&(s.phase=='final')].to_string(index=False));print(rev.to_string(index=False));print(pd.read_csv(E/'paired_bootstrap.csv').to_string(index=False))
if __name__=='__main__':execute()
