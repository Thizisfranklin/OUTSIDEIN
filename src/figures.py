"""Reproduce publication-quality evidence exhibits from the saved experiments."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np,pandas as pd
from src.model import ROOT
F=ROOT/'figures';E=ROOT/'experiments';P=ROOT/'data/processed'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.labelcolor':'#243f4e','text.color':'#10293d','axes.edgecolor':'#b9c9cc','xtick.color':'#526b76','ytick.color':'#526b76','figure.facecolor':'white','axes.facecolor':'white'})
TEAL='#067f79';NAVY='#183a54';AMBER='#b96f23';GRAY='#8b9ca5'
def save(fig,name):
    fig.tight_layout();fig.savefig(F/(name+'.png'),dpi=200,bbox_inches='tight',facecolor='white');fig.savefig(F/(name+'.svg'),bbox_inches='tight');plt.close(fig)
def run():
    c=pd.read_csv(P/'corporate.csv'); p=pd.read_csv(E/'forecasts.csv');s=pd.read_csv(E/'metrics.csv');r=pd.read_csv(E/'revenue_metrics.csv')
    fig,ax=plt.subplots(figsize=(7.9,3.25)); x=np.arange(len(c));ax.plot(x,c.members_m,color=NAVY,lw=2.4);ax.axvspan(35.5,36.5,color='#f7e9d8');ax.scatter([35],[c.members_m.iloc[35]],color=TEAL,zorder=5)
    ax.annotate('301.63M\nlast regular quarter',(35,301.63),xytext=(26,262),arrowprops=dict(arrowstyle='-',color=TEAL),color=TEAL);ax.set_xticks(x[::4],c.quarter[::4].str[:4]);ax.set_ylabel('Paid memberships (millions)');ax.grid(axis='y',alpha=.18);save(fig,'membership_history')
    main=s.query("h==1 and lag_days==7 and phase=='final'").sort_values('MAE_m',ascending=False)
    names={'history_ridge':'History ridge','alt_ridge':'Alternative ridge','control_ridge':'Attention control','historical_median':'Historical median','persistence':'Persistence','seasonal':'Seasonal growth','previous_change':'Previous growth'}
    fig,ax=plt.subplots(figsize=(7.9,3.6));colors=[TEAL if m=='alt_ridge' else NAVY if m=='history_ridge' else GRAY for m in main.model];bars=ax.barh(main.model.map(names),main.MAE_m,color=colors);ax.bar_label(bars,fmt='%.2f',padding=4);ax.set_xlim(0,10);ax.set_xlabel('Mean absolute error (millions of memberships)');ax.grid(axis='x',alpha=.17);save(fig,'model_comparison')
    g=p.query("h==1 and alt_lag_days==7 and phase=='final' and model=='alt_ridge'").sort_values('quarter');hist=p.query("h==1 and alt_lag_days==7 and phase=='final' and model=='history_ridge'").sort_values('quarter')
    fig,ax=plt.subplots(figsize=(7.9,3.6));x=np.arange(len(g));ax.fill_between(x,g.lo_m,g.hi_m,color=TEAL,alpha=.16,label='Empirical 80% band');ax.plot(x,g.actual_m,'o-',color=NAVY,label='Reported');ax.plot(x,g.pred_m,'o--',color=TEAL,label='Alternative ridge');ax.plot(x,hist.pred_m,':',color=GRAY,label='History ridge');ax.set_xticks(x,g.quarter,rotation=30);ax.set_ylabel('Paid memberships (M)');ax.legend(loc='upper left',ncols=2,frameon=False,fontsize=8.5);ax.grid(axis='y',alpha=.18);save(fig,'reconstruction')
    g=s.query("phase=='final' and lag_days==7 and model in ['alt_ridge','history_ridge','historical_median']")
    fig,ax=plt.subplots(figsize=(7.9,3.4))
    for m,color in [('alt_ridge',TEAL),('history_ridge',NAVY),('historical_median',GRAY)]:
        q=g[g.model==m];ax.plot(q.h,q.MAE_m,'o-',label=names[m],color=color,lw=2.5)
    ax.set_xticks([1,2,4]);ax.set_xlabel('Number of hidden quarters');ax.set_ylabel('MAE (million)');ax.legend(frameon=False);ax.grid(axis='y',alpha=.18);save(fig,'blackout_duration')
    g=r.query("phase=='final'").sort_values('MAE_pp',ascending=False);nm={'lag_revenue_growth':'Lag revenue growth','financial_ridge':'Financial ridge','alt_revenue_ridge':'Financial + attention','reconstructed_kpi_ridge':'Financial + attention + KPI'}
    fig,ax=plt.subplots(figsize=(7.9,2.7));b=ax.barh(g.model.map(nm),g.MAE_pp,color=[TEAL if x=='reconstructed_kpi_ridge' else GRAY for x in g.model]);ax.bar_label(b,fmt='%.2f',padding=3);ax.set_xlim(0,6);ax.set_xlabel('Revenue YoY growth MAE (percentage points)');ax.grid(axis='x',alpha=.18);save(fig,'revenue_comparison')
    f=pd.read_csv(P/'features.csv').query("h==1 and alt_lag_days==7 and quarter<='2024Q4'").copy();f['netadds']=f.actual_change
    fig,axes=plt.subplots(2,1,figsize=(7.9,4.1),sharex=True);x=np.arange(len(f));axes[0].plot(x,100*np.expm1(f.netflix_yoy),color=TEAL,label='Netflix');axes[0].plot(x,100*np.expm1(f.streaming_yoy),color=GRAY,label='Streaming media');axes[0].axhline(0,color='#abb9be',lw=.8);axes[0].set_ylabel('Views YoY (%)');axes[0].legend(frameon=False,ncols=2);axes[1].bar(x,f.netadds,color=NAVY);axes[1].set_ylabel('Net additions (M)');axes[1].set_xticks(x[::4],f.quarter.iloc[::4]);axes[1].grid(axis='y',alpha=.18);save(fig,'attention_growth')
    g=p.query("h==1 and alt_lag_days==7 and model=='alt_ridge' and actual_m==actual_m").copy();g['rolling_mae']=g.abs_error.rolling(4,min_periods=4).mean();fig,ax=plt.subplots(figsize=(7.9,3.3));x=np.arange(len(g));ax.plot(x,g.abs_error,'.-',color=GRAY,label='Quarter error');ax.plot(x,g.rolling_mae,color=TEAL,lw=2,label='4-quarter running MAE');ax.set_xticks(x[::3],g.quarter.iloc[::3],rotation=25);ax.set_ylabel('Absolute error (M)');ax.legend(frameon=False);ax.grid(axis='y',alpha=.18);save(fig,'rolling_error')
    # Correlation is exploratory, not a causal result.
    f=f[['actual_change','netflix_yoy','streaming_yoy','netflix_spike_fraction','lag_rev_yoy']].dropna(); corr=f.corr()
    fig,ax=plt.subplots(figsize=(5.6,4.3));im=ax.imshow(corr,cmap='RdBu',vmin=-1,vmax=1);short=['Net adds','Netflix views','Industry views','Peak month share','Prior rev growth'];ax.set_xticks(range(5),short,rotation=35,ha='right');ax.set_yticks(range(5),short)
    for i in range(5):
        for j in range(5):ax.text(j,i,f'{corr.iloc[i,j]:.2f}',ha='center',va='center',color='white' if abs(corr.iloc[i,j])>.65 else NAVY)
    fig.colorbar(im,ax=ax,shrink=.8);save(fig,'correlations')
    corr.to_csv(E/'exploratory_correlations.csv')
if __name__=='__main__':run()
