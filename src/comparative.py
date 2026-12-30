"""Reproduce the cross-company disclosure and monetization studies from issuer snapshots."""
from pathlib import Path
import json, numpy as np, pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
R=Path(__file__).resolve().parents[1]; D=R/'data/comparative'; E=R/'experiments'; F=R/'figures'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.spines.top':False,'axes.spines.right':False,'axes.labelcolor':'#263833','xtick.color':'#42534f','ytick.color':'#42534f','axes.edgecolor':'#b7c4bd','grid.color':'#dce3df','figure.facecolor':'white','axes.facecolor':'white','savefig.bbox':'tight'})
GREEN='#245e50'; DARK='#183529'; GOLD='#c0803d'; GRAY='#8c9a98'; BLUE='#2f617e'
def read(n):return pd.read_csv(D/f'{n}.csv')
def save(fig,n):
    fig.savefig(F/f'{n}.png',dpi=150);fig.savefig(F/f'{n}.svg');plt.close(fig)
def native(o):
    return json.loads(o.to_json(orient='records'))
def case_meta():
    m=read('meta'); train=m.iloc[:5]; test=m.iloc[5:9].copy()
    anchor=train.iloc[-1]; ratio=(train.facebook_dau_m/train.family_dap_m).median()
    trend=(anchor.facebook_dau_m-train.iloc[0].facebook_dau_m)/4
    h=np.arange(1,5); test['h']=h
    test['persistence_m']=anchor.facebook_dau_m
    test['trend_m']=anchor.facebook_dau_m+h*trend
    test['bridge_m']=test.family_dap_m*ratio
    metrics=pd.DataFrame([{'model':k,'mae_m':float(np.abs(test[k]-test.facebook_dau_m).mean()),'n':4} for k in ['persistence_m','trend_m','bridge_m']])
    test.to_csv(E/'meta_blackout.csv',index=False);metrics.to_csv(E/'meta_metrics.csv',index=False)
    post=m.iloc[-1]; out={'period':post.quarter,'estimate_m':float(post.family_dap_m*(m.iloc[:9].facebook_dau_m/m.iloc[:9].family_dap_m).median()),'actual':None}
    fig,ax=plt.subplots(figsize=(9,4.2));x=np.arange(9);ax.plot(x,m.facebook_dau_m.iloc[:9],'-o',label='Reported Facebook DAU',color=DARK,lw=2.6)
    for k,label,col in [('bridge_m','Family DAP ratio bridge',GREEN),('trend_m','Historical trend',GOLD),('persistence_m','Last disclosed',GRAY)]:
        ax.plot(np.arange(4,9),[anchor.facebook_dau_m]+list(test[k]),'--o',label=label,color=col,lw=2,ms=4)
    ax.axvline(4,color=GRAY,ls=':');ax.text(4.13,1935,'Freeze Facebook history',color=GRAY,fontsize=10)
    ax.set_xticks(x,m.quarter.iloc[:9],rotation=35,ha='right');ax.set_ylabel('Facebook DAU (millions)');ax.grid(axis='y');ax.legend(ncol=2,loc='upper left',frameon=False,fontsize=10);fig.tight_layout();save(fig,'meta_bridge')
    return {'data':native(m),'test':native(test),'metrics':native(metrics),'post':out,'ratio':float(ratio)}
def case_roblox():
    m=read('roblox_monthly');q=read('roblox_quarter');actual=float(q.iloc[-1].bookings_usd_m)
    m['midpoint']=(m.bookings_low_usd_m+m.bookings_high_usd_m)/2
    m['estimated_quarter']=m.midpoint.expanding().mean()*3
    m['signed_error']=m.estimated_quarter-actual
    m['lead_days']=(pd.to_datetime(q.iloc[-1].release_date)-pd.to_datetime(m.release_date)).dt.days
    m.to_csv(E/'roblox_cadence.csv',index=False)
    old=float(q.iloc[0].bookings_usd_m)
    fig,ax=plt.subplots(figsize=(9,4.1));vals=[old,*m.estimated_quarter];labels=['Q4 level','Jan report','Jan + Feb','All 3 months'];cols=[GRAY,BLUE,BLUE,GREEN];b=ax.bar(labels,vals,color=cols,width=.58);ax.axhline(actual,color=GOLD,lw=2.4,label=f'Q1 reported: ${actual:.1f}M')
    for v,rect in zip(vals,b):ax.text(rect.get_x()+rect.get_width()/2,v+5,f'{v:.1f}',ha='center',fontsize=11)
    ax.set_ylim(0,990);ax.set_ylabel('Q1 booking estimate ($M)');ax.grid(axis='y');ax.legend(frameon=False,loc='lower right');save(fig,'roblox_cadence')
    return {'monthly':native(m),'actual':actual,'prior':old,'sum_low':float(m.bookings_low_usd_m.sum()),'sum_high':float(m.bookings_high_usd_m.sum())}
def case_growth():
    sp=read('spotify');du=read('duolingo');dd=read('doordash')
    for df in [sp,du]:df['paid_share_pct']=100*df.paid_subscribers_m/df.mau_m
    du['dau_share_pct']=100*du.dau_m/du.mau_m
    dd['gov_per_order']=dd.marketplace_gov_usd_m/dd.orders_m;dd['revenue_gov_pct']=100*dd.revenue_usd_m/dd.marketplace_gov_usd_m
    for name,df in [('spotify',sp),('duolingo',du),('doordash',dd)]:df.to_csv(E/f'{name}_derived.csv',index=False)
    # Common year-end comparisons; ratio identity, not actual customer conversion or causality.
    rows=[]
    for name,df in [('Spotify',sp),('Duolingo',du)]:
        a=df.set_index('quarter').loc['2024Q4'];b=df.set_index('quarter').loc['2025Q4']
        crowd=np.log(b.mau_m/a.mau_m)*100;share=np.log((b.paid_subscribers_m/b.mau_m)/(a.paid_subscribers_m/a.mau_m))*100
        rows.append({'company':name,'period':'2024Q4–2025Q4','audience_log_pts':float(crowd),'share_log_pts':float(share),'paid_log_pts':float(crowd+share),'start_share_pct':float(a.paid_share_pct),'end_share_pct':float(b.paid_share_pct)})
    g=pd.DataFrame(rows);g.to_csv(E/'growth_decomposition.csv',index=False)
    a=dd.set_index('quarter').loc['2024Q4'];b=dd.set_index('quarter').loc['2025Q4']; comps={'orders':float(100*np.log(b.orders_m/a.orders_m)),'gov_per_order':float(100*np.log(b.gov_per_order/a.gov_per_order)),'revenue_per_gov':float(100*np.log(b.revenue_gov_pct/a.revenue_gov_pct))};comps['total']=sum(comps.values())
    fig,axs=plt.subplots(1,2,figsize=(10,4.2),sharex=True); qs=['2024Q1','2024Q2','2024Q3','2024Q4','2025Q1','2025Q2','2025Q3','2025Q4']
    for ax,name,df in zip(axs,['Duolingo','Spotify'],[du,sp]):
        z=df.set_index('quarter').loc[qs];x=np.arange(len(z));ax.plot(x,z.mau_m/z.mau_m.iloc[0]*100,'-o',label='Audience',color=GRAY,lw=2.3);ax.plot(x,z.paid_subscribers_m/z.paid_subscribers_m.iloc[0]*100,'-o',label='Paid subscribers',color=GREEN,lw=2.3);ax.set_title(name,fontweight='bold',loc='left');ax.set_xticks([0,3,7],['24Q1','24Q4','25Q4']);ax.set_ylim(90,180);ax.grid(axis='y');ax.set_ylabel('Index (2024Q1 = 100)');ax.legend(frameon=False,fontsize=9,loc='upper left')
    fig.tight_layout();save(fig,'subscription_growth')
    fig,ax=plt.subplots(figsize=(8,3.8));x=np.arange(2);ax.bar(x-.18,g.audience_log_pts,.36,color=GRAY,label='Audience contribution');ax.bar(x+.18,g.share_log_pts,.36,color=GREEN,label='Paid-share contribution');ax.axhline(0,color=DARK,lw=.8);ax.set_xticks(x,g.company);ax.set_ylabel('Log points');ax.grid(axis='y');ax.legend(frameon=False);save(fig,'paid_decomposition')
    fig,ax=plt.subplots(figsize=(8.8,3.9));keys=['orders','gov_per_order','revenue_per_gov'];values=[comps[k] for k in keys];labels=['Order volume','Value per order','Revenue / GOV'];baseline=0
    for i,v in enumerate(values):ax.bar(i,v,bottom=baseline,color=GREEN if v>=0 else GOLD,width=.6);ax.text(i,baseline+v+(1 if v>=0 else -1.5),f'{v:+.1f}',ha='center',va='bottom' if v>=0 else 'top');baseline+=v
    ax.bar(3,comps['total'],color=DARK,width=.6);ax.text(3,comps['total']+1,f"{comps['total']:.1f}",ha='center');ax.set_xticks(range(4),labels+['Revenue growth']);ax.set_ylabel('Log points');ax.set_ylim(-2,max(40,comps['total']+5));ax.grid(axis='y');save(fig,'doordash_decomposition')
    return {'spotify':native(sp),'duolingo':native(du),'doordash':native(dd),'decomposition':native(g),'marketplace':comps}
def case_airbnb():
    a=read('airbnb');overlap=a.query('year==2024');out={'old_m':float(overlap.iloc[0].bookings_m),'new_m':float(overlap.iloc[1].bookings_m),'delta_rounded_m':float(overlap.iloc[1].bookings_m-overlap.iloc[0].bookings_m)}
    fig,ax=plt.subplots(figsize=(8.2,3.8));old=a.query('vintage<=2024').drop_duplicates('year',keep='last');new=a.query('vintage==2025');ax.plot(old.year,old.bookings_m,'-o',lw=2.6,color=BLUE,label='Nights & experiences');ax.plot(new.year,new.bookings_m,'--o',lw=2.6,color=GREEN,label='Nights & seats (includes services)');ax.scatter([2024],[492],s=115,facecolor='none',edgecolor=GOLD,lw=2,zorder=5);ax.annotate('2024 overlap: both 492M (rounded)',(2024,492),xytext=(2022.7,520),arrowprops={'arrowstyle':'-','color':GOLD},fontsize=9);ax.set_xticks(range(2021,2026));ax.set_ylim(270,560);ax.set_ylabel('Booked units (millions)');ax.grid(axis='y');ax.legend(frameon=False,fontsize=9,loc='upper left');save(fig,'airbnb_definition')
    return {'data':native(a),'overlap':out}
def main():
    out={'meta':case_meta(),'roblox':case_roblox(),'growth':case_growth(),'airbnb':case_airbnb(),'events':native(read('disclosures'))}
    (E/'comparative_results.json').write_text(json.dumps(out,indent=2)+'\n')
    print('Meta MAE:',out['meta']['metrics']); print('Roblox:',out['roblox']['monthly']); print('Paid:',out['growth']['decomposition']);print('DoorDash:',out['growth']['marketplace'])
if __name__=='__main__':main()
