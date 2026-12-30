import fs from 'node:fs/promises';
import path from 'node:path';
import {Presentation,PresentationFile} from '@oai/artifact-tool';
import {makeSpeakerNotesParagraphs,finalizePresentation,applyPresentationChartFont} from '/home/agent/.codex/skills/builtins/presentations/container_tools/artifact_tool_utils.mjs';
const dir=path.dirname(new URL(import.meta.url).pathname),root=path.join(dir,'../OutsideIn'),data=JSON.parse(await fs.readFile(path.join(dir,'data.json'),'utf8'));
const p=Presentation.create({slideSize:{width:1280,height:720}});
const N='#10293D',T='#067F79',M='#526B76',G='#9AAEB6',W='#FFFFFF',L='#E1E7E9',A='#AC6516';
const sec='Netflix SEC EDGAR shareholder letters, 2016Q1–2025Q1. https://www.sec.gov/edgar/browse/?CIK=1065280';
const wiki='Wikimedia Analytics API, monthly English Wikipedia article views. https://doc.wikimedia.org/generated-data-platform/aqs/analytics-api/documentation/access-policy.html';
const results='OutsideIn experiments/metrics.csv, experiments/forecasts.csv, experiments/revenue_metrics.csv (offline reproduction).';
function text(s,name,str,x,y,w,h,pt=20,color=N,bold=false){
 const q=s.shapes.add({name,geometry:'textbox',position:{left:x,top:y,width:w,height:h},fill:'none',line:{style:'solid',fill:'none',width:0}});
 q.text=str;q.text.style={typeface:'Arial',fontSize:pt+'pt',color,bold,verticalAlignment:'top',wrap:'wrap',insets:{left:0,right:0,top:0,bottom:0}};return q;
}
function rect(s,x,y,w,h,fill){return s.shapes.add({geometry:'rect',position:{left:x,top:y,width:w,height:h},fill,line:{style:'solid',fill:'none',width:0}})}
function base(title,sub,source='Source: OutsideIn research dataset and experiments') {
 const s=p.slides.add();s.background.fill=W;
 text(s,'Title',title,64,46,1152,69,31,N,true);text(s,'Subtitle',sub.replace(/\.$/,''),64,118,1152,58,16,M);
 rect(s,64,647,1152,1,L);text(s,'Source',source,64,659,1110,32,10,M);
 return s;
}
function note(s,cues,sources=[sec,wiki,results]){s.speakerNotes.text=makeSpeakerNotesParagraphs({cues,sources});}
function call(s,x,y,w,number,label,body){text(s,'Metric',number,x,y,w,78,43,T,true);text(s,'Panel heading',label,x,y+83,w,55,19,N,true);text(s,'Supporting detail',body,x,y+145,w,130,17,M)}
function pair(s,x,y,w,head,body){text(s,'Panel heading',head,x,y,w,43,21,N,true);text(s,'Explanation',body,x,y+48,w,145,18,M)}
function chart(s,type,cats,series,x=64,y=190,w=780,h=430,options={}){
 const config={position:{left:x,top:y,width:w,height:h},categories:cats,series,hasLegend:series.length>1,legend:{position:'bottom',textStyle:{typeface:'Arial',fontSize:'12pt'}},xAxis:{textStyle:{typeface:'Arial',fontSize:'12pt'},line:{style:'solid',fill:L,width:1}},yAxis:{textStyle:{typeface:'Arial',fontSize:'12pt'},majorGridlines:{style:'solid',fill:L,width:1}},chartFill:W,plotAreaFill:W,...options};
 const ch=s.charts.add(type,config);applyPresentationChartFont(ch,{fontFamily:'Arial'});return ch;
}
const get=(h,lag,m)=>data.metrics.find(x=>x.h===h&&x.lag_days===lag&&x.model===m);
const round=n=>+n.toFixed(2);
{
 const s=p.slides.add();s.background.fill=N;rect(s,64,72,80,6,T);text(s,'Title','OutsideIn',64,148,1140,112,59,W,true);text(s,'Subtitle','Reconstructing hidden corporate performance\nwith alternative data',64,268,1080,136,31,'#D2E5E5');text(s,'Attribution','Independent quantitative research  /  Franklin Osualaaham',64,541,1080,48,17,W);text(s,'Date','December 2026',64,600,600,36,15,'#AEC4CA');note(s,['Introduce the business problem: what happens when a key metric disappears from reporting?','This is independent undergraduate portfolio research, not investment advice or affiliated research.']);
}
{
 const s=base('The signal adds little beyond history','2023Q1–2024Q4 final evaluation, one-quarter blackout; eight observations');
 call(s,64,230,355,'4.44M','Alternative ridge MAE','Compared with 4.61M for the same model without digital attention.');
 call(s,456,230,350,'4.06M','Attention control MAE','The related and broad attention control performed better, weakening attribution.');
 call(s,847,230,340,'19.71M','Four-quarter blackout MAE','A longer disclosure gap substantially increases reconstruction error.');
 note(s,['Lead with the modest incremental improvement (0.17M), not the 50% gain over persistence. A historical median also beat the alternative ridge on MAE.','Long blackout performance is the central reliability finding.']);
}
{
 const s=base('Netflix removes regular membership reporting','Paid memberships reached 301.63M at 2024Q4, the last regularly disclosed quarter.','Source: Netflix 2024Q4 shareholder letter and 2025Q1 Form 10-Q');
 const c=data.corporate.filter(x=>x.quarter.endsWith('Q4')&&x.members_m!=null);
 chart(s,'line',c.map(x=>x.quarter),[{name:'Paid memberships (M)',values:c.map(x=>x.members_m),line:{style:'solid',fill:T,width:4},marker:{symbol:'circle',size:7}}],64,195,790,425,{hasLegend:false,yAxis:{min:0,textStyle:{typeface:'Arial',fontSize:'12pt'},majorGridlines:{style:'solid',fill:L,width:1}}});
 pair(s,885,215,315,'What changed','Routine quarterly paid-membership and ARM reporting ended with Q1 2025 earnings. Milestone reporting may continue.');
 pair(s,885,420,315,'Research implication','Subsequent point estimates cannot be scored against regular ground truth.');
 note(s,['Netflix announced the change in April 2024 and reaffirmed it in January 2025. The quarter-end paid membership series is rounded to two decimals in millions.'],[sec,'https://www.sec.gov/Archives/edgar/data/1065280/000106528025000033/ex991_q424.htm','https://www.sec.gov/Archives/edgar/data/1065280/000106528025000176/nflx-20250331.htm']);
}
{
 const s=base('Build a dated research dataset','37 corporate quarter records and 468 monthly proxy observations, including the undisclosed 2025Q1 target.');
 pair(s,64,211,345,'Corporate source','SEC 8-K earnings letters. Paid subscriptions, consolidated revenue and original disclosure date.');
 pair(s,447,211,345,'Alternative source','English Wikipedia monthly user views for Netflix, streaming media, Spotify and Wikipedia.');
 pair(s,830,211,345,'Availability rule','Corporate dates are original SEC filing dates. Monthly proxy availability assumes +7 days; +30 days is a stress test.');
 rect(s,64,487,1152,98,'#E7F2F0');text(s,'Limitation','Historical pageview vintages are unavailable. The study is an availability-constrained retrospective experiment, not a certified point-in-time feed.',88,507,1105,66,19,N,true);
 note(s,['Pageviews measure public attention, not subscribers, usage or payments.','Membership history starts 2016Q1; total company revenue history starts 2017Q1. No synthetic observations.']);
}
{
 const s=base('Hide labels before forecasting','Every scenario freezes the last available membership and financial history at its blackout anchor.');
 const xs=[64,354,644,934];const names=['Anchor','Blackout','Cutoff','Reveal'];const desc=['Last allowed corporate quarter','Hide all KPI labels after anchor','Quarter end +10 days; proxy date filter','Official earnings letter if available'];
 xs.forEach((x,i)=>{rect(s,x,230,255,195,i===2?'#E7F2F0':'#F1F4F5');text(s,'Panel heading',names[i],x+18,250,219,38,22,i===2?T:N,true);text(s,'Explanation',desc[i],x+18,310,219,100,18,M)});
 text(s,'Method','Train expanding-window ridge only on labels at or before the anchor. Refit standardization on each training slice. Compare fixed benchmarks and a control.',64,472,1152,100,22,N);
 note(s,['For target t and blackout h, anchor t-h. Model cumulative membership growth and add it to anchor level. Test one, two and four quarters.','Sequential evaluation is prequential: released prior quarters may enter future origins outside each blackout.']);
}
{
 const s=base('A simple median beats the alternative ridge','Mean absolute membership error (M), 2023Q1–2024Q4; lower is better');
 const ms=['persistence','seasonal','previous_change','history_ridge','alt_ridge','historical_median','control_ridge'];
 const labels=['Persistence','Seasonal','Prior change','History ridge','Alternative ridge','Historical median','Attention control'];
 chart(s,'bar',labels,[{name:'MAE (M)',values:ms.map(m=>round(get(1,7,m).MAE_m)),fill:G,points:ms.map((m,i)=>({idx:i,fill:m==='alt_ridge'?T:m==='history_ridge'?N:G}))}],64,188,820,430,{barOptions:{direction:'bar',grouping:'clustered'},hasLegend:false,dataLabels:{showValue:true,position:'outEnd',textStyle:{typeface:'Arial',fontSize:'12pt'},numberFormatCode:'0.00'},yAxis:{min:0,max:10,textStyle:{typeface:'Arial',fontSize:'12pt'},majorGridlines:{style:'solid',fill:L,width:1}}});
 pair(s,910,220,295,'Matched increment','4.44M versus 4.61M, a 3.6% lower MAE.');
 pair(s,910,411,295,'No robust advantage','Paired bootstrap range for loss difference: −0.82M to +0.46M (exploratory).');
 note(s,['The 3.6% reduction is relative to the matched history ridge, not an accuracy percentage.','The block bootstrap is an exploratory uncertainty summary with only eight dependent observations.']);
}
{
 const s=base('The model misses the Q4 2024 surge','One-quarter blackout estimates vs reported paid memberships (M)');
 let g=data.forecasts.filter(x=>x.model==='alt_ridge');
 chart(s,'line',g.map(x=>x.quarter),[{name:'Reported (M)',values:g.map(x=>x.actual_m),line:{style:'solid',fill:N,width:4}},{name:'Alternative estimate (M)',values:g.map(x=>round(x.pred_m)),line:{style:'solid',fill:T,width:3}}],64,185,835,430);
 call(s,940,215,265,'11.27M','Largest final error','Q4 2024 estimated 290.36M vs. reported 301.63M. Neither operational flag warned at cutoff.');
 note(s,['This quarter illustrates why historical estimates should not be assumed reliable around shifts in monetization or acquisition.','The actual remains hidden until reveal in Research Replay.']);
}
{
 const s=base('Longer blackouts degrade reconstruction','Same eight final quarters; model estimates cumulative hidden membership growth.');
 const hs=[1,2,4];
 chart(s,'line',hs.map(x=>x+' qtr'),[{name:'Alternative ridge',values:hs.map(h=>round(get(h,7,'alt_ridge').MAE_m)),line:{style:'solid',fill:T,width:4},marker:{symbol:'circle',size:7}},{name:'History ridge',values:hs.map(h=>round(get(h,7,'history_ridge').MAE_m)),line:{style:'solid',fill:N,width:3}},{name:'Median',values:hs.map(h=>round(get(h,7,'historical_median').MAE_m)),line:{style:'solid',fill:G,width:3}}],64,190,820,425,{yAxis:{min:0,textStyle:{typeface:'Arial',fontSize:'12pt'},majorGridlines:{style:'solid',fill:L,width:1}}});
 pair(s,915,225,290,'Four quarters','19.71M error versus 10.59M for the median.');
 pair(s,915,414,290,'Wide uncertainty','Four-quarter alternative band averages 59.12M across only five calibrated origins.');
 note(s,['The long horizon is a synthetic historical concealment of real labels, not generated data.','Coverage can rise mechanically because bands are wide.']);
}
{
 const s=base('Uncertainty and monitoring require restraint','Nominal empirical residual band targets 80% coverage; chronological dependence prevents a guarantee.');
 call(s,64,225,350,'5 / 8','Actuals within the band','62.5% realized one-quarter coverage, below the nominal 80% target.');
 call(s,459,225,350,'9.70M','Mean band width','A wide band can make an estimate operationally uninformative.');
 call(s,854,225,340,'4.58M','MAE with 30-day lag','A missing final month modestly erodes one-quarter performance.');
 note(s,['The method uses previously revealed absolute forecast errors only. Early origins without five calibration errors return no interval.','Range and error-doubling flags are heuristics. Q4 2024 is a miss with neither flag.']);
}
{
 const s=base('Growth signals do not improve revenue forecasts','Next-quarter revenue YoY growth forecast; mean absolute error (percentage points), eight final targets');
 const ms=['lag_revenue_growth','financial_ridge','alt_revenue_ridge','reconstructed_kpi_ridge'];let vals=ms.map(x=>round(data.revenue.find(y=>y.model===x).MAE_pp));
 chart(s,'bar',['Lag growth','Financial ridge','Add attention','Add attention + KPI'],[{name:'MAE (pp)',values:vals,fill:G,points:[{idx:3,fill:T}]}],64,190,825,420,{hasLegend:false,barOptions:{direction:'bar',grouping:'clustered'},dataLabels:{showValue:true,position:'outEnd',numberFormatCode:'0.00',textStyle:{typeface:'Arial',fontSize:'12pt'}}});
 pair(s,916,210,290,'GrowthDNA','Neither attention nor reconstructed net additions beats lagged revenue growth.');
 pair(s,916,420,290,'Interpretation','Pricing, plan mix and ads can separate membership from monetization.');
 note(s,['Revenue target is one quarter ahead of the current cutoff; train only on previously published target revenue.','No stock return or trading strategy was tested.']);
}
{
 const s=base('MetricForensics tracks reporting changes','The system separates disclosure changes from product changes using source-linked evidence.');
 const items=[['Oct 2018','Paid-only guidance; free trial reporting to end in 2020'],['Oct 2019','Regional segmentation and global guidance scope'],['Oct 2022','Stop providing quarterly paid membership guidance'],['Apr 2024 / Jan 2025','Announcement and confirmation of regular KPI cessation']];
 items.forEach((v,i)=>{text(s,'Date',v[0],70,200+i*94,305,54,18,T,true);text(s,'Event',v[1],385,200+i*94,805,57,19,N);rect(s,64,272+i*94,1152,1,L)});
 text(s,'Caveat','Scoped rules: 6/6 positive candidates detected, 0 false positives in 11 manually reviewed candidates. In-sample rule check, not corpus-level accuracy.',64,580,1152,58,14,M);
 note(s,['The reviewed reference set is a candidate-level convenience sample. Rule refinements were informed by the same examples.','The later Q1 2025 filing confirms the actual reporting boundary.']);
}
{
 const s=base('A replay tool makes the evidence inspectable','Choose a historical quarter, duration, proxy delay and signal set; reveal only after reviewing estimates.');
 pair(s,64,210,355,'Before reveal','Anchor filing, assumed proxy dates, competing estimates, residual intervals and reliability flags.');
 pair(s,455,210,355,'After reveal','Reported result and signed forecast error, with original target filing link.');
 pair(s,845,210,355,'Unverified period','Q1 2025 has an estimate but no regularly reported actual. The tool disables reveal.');
 rect(s,64,486,1152,102,'#E7F2F0');text(s,'Implementation','Python + pandas + scikit-learn + SQLite. Offline interactive HTML, read-only FastAPI endpoint, reproducibility tests.',88,510,1104,58,21,N,true);
 note(s,['Demo with 2024Q4 and the four-quarter blackout; show how the forecast responds to excluding either signal.','The offline UI contains labels for demonstration and is not an access-control mechanism.']);
}
{
 const s=base('Treat the estimates as hypotheses','The evidence supports a research workflow, not a reliable substitute for discontinued internal metrics.');
 pair(s,64,216,355,'What holds','Historic disclosures can be consistently extracted and concealed. Public proxies can be tested against transparent baselines.');
 pair(s,455,216,355,'What fails','No stable incremental advantage over simple benchmarks. Long blackout errors and uncertainty become material.');
 pair(s,845,216,355,'Next research','Obtain audited historical proxy vintages, independent transaction or usage data and additional company cases. Pre-register a new prospective test.');
 text(s,'Closing','No investment return claim. No post-disclosure actual inferred from the model.',64,565,1152,45,20,T,true);
 note(s,['A credible negative or mixed result is still decision-relevant. Emphasize uncertainty and the clear next steps.']);
}
const draft=path.join(dir,'candidate.pptx');await (await PresentationFile.exportPptx(p)).save(draft);
