"""Build the current comparative working paper and executive research memo."""
from pathlib import Path
import json
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, KeepTogether, PageBreak
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER
from reportlab.lib.pagesizes import letter
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
R=Path(__file__).resolve().parents[1];F=R/'figures';E=R/'experiments';P=R/'reports'
D=json.loads((E/'comparative_results.json').read_text())
font_dir=Path('/usr/share/fonts/truetype/liberation')
SER='Times-Roman';BOLD='Times-Bold';ITAL='Times-Italic'
if (font_dir/'LiberationSerif-Regular.ttf').exists():
 for alias,suffix in [('ResearchSerif','Regular'),('ResearchSerifBold','Bold'),('ResearchSerifItalic','Italic'),('ResearchSerifBoldItalic','BoldItalic')]:pdfmetrics.registerFont(TTFont(alias,str(font_dir/f'LiberationSerif-{suffix}.ttf')))
 pdfmetrics.registerFontFamily('ResearchSerif',normal='ResearchSerif',bold='ResearchSerifBold',italic='ResearchSerifItalic',boldItalic='ResearchSerifBoldItalic');SER='ResearchSerif';BOLD='ResearchSerifBold';ITAL='ResearchSerifItalic'
body=ParagraphStyle('body',fontName=SER,fontSize=11.5,leading=15.1,alignment=TA_JUSTIFY,spaceAfter=8)
head=ParagraphStyle('head',fontName=BOLD,fontSize=15,leading=19,spaceBefore=10,spaceAfter=7,keepWithNext=True)
sub=ParagraphStyle('sub',parent=head,fontSize=12,leading=15)
tit=ParagraphStyle('title',fontName=BOLD,fontSize=24,leading=27,alignment=TA_CENTER,spaceAfter=12)
auth=ParagraphStyle('auth',fontName=SER,fontSize=12,leading=16,alignment=TA_CENTER,spaceAfter=7)
small=ParagraphStyle('small',fontName=SER,fontSize=10,leading=12.5,spaceAfter=6)
cell=ParagraphStyle('cell',fontName=SER,fontSize=10.5,leading=13)
bcell=ParagraphStyle('bcell',parent=cell,fontName=BOLD)
def p(s):return Paragraph(s,body)
def h(s):return Paragraph(s,head)
def sh(s):return Paragraph(s,sub)
def cap(s):return Paragraph(s,small)
def table(rows,widths):
 t=Table([[Paragraph(str(v),bcell if i==0 else cell) for v in row] for i,row in enumerate(rows)],colWidths=widths,repeatRows=1,hAlign='LEFT')
 t.setStyle(TableStyle([('LINEABOVE',(0,0),(-1,0),.8,colors.black),('LINEBELOW',(0,0),(-1,0),.45,colors.black),('LINEBELOW',(0,-1),(-1,-1),.8,colors.black),('VALIGN',(0,0),(-1,-1),'TOP'),('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5)]));return t
def fig(name,caption,w=451,hmax=225):
 img=Image(str(F/name));scale=min(w/img.imageWidth,hmax/img.imageHeight);img.drawWidth=img.imageWidth*scale;img.drawHeight=img.imageHeight*scale
 return KeepTogether([img,cap(caption)])
def source(txt,url):return cap(f'Source: <link href="{url}" color="#245e50">{txt}</link>. Numeric extracts and complete source registry accompany the manuscript.')
def footer(c,d):
 c.setFont(SER,9);c.drawCentredString(306,35,str(d.page))
def pdf(name,flow):
 SimpleDocTemplate(str(P/name),pagesize=letter,leftMargin=66,rightMargin=66,topMargin=56,bottomMargin=57,title=name.replace('_',' ').replace('.pdf',''),author='Franklin Osualaaham').build(flow,onFirstPage=footer,onLaterPages=footer)
m=D['meta'];r=D['roblox'];g=D['growth'];a=D['airbnb'];mp=g['marketplace']
flow=[Paragraph('Operating Metrics After Disclosure Changes',tit),Paragraph('Evidence from seven digital businesses',auth),Paragraph('Franklin Osualaaham<br/>December 2026<br/>Working paper',auth),Spacer(1,10),
sh('Abstract'),p('I investigate whether analysts can recover and interpret operating performance when corporate reporting changes. I combine original issuer disclosures, controlled historical concealment, publicly observable attention and business-specific accounting decompositions. The evidence spans seven businesses and several reporting regimes. With Facebook daily active users concealed over 2023, a bridge from retained Family of Apps daily active people reduces mean absolute error relative to a constant anchor but underperforms an extrapolated historical trend. In a distinct pre-release Netflix experiment, digital attention does not consistently outperform simpler benchmarks. A Roblox replay quantifies the information lead lost when monthly disclosure ends. Subscriber growth decompositions for Duolingo and Spotify, a DoorDash transaction decomposition and an Airbnb definition comparison establish why operating metrics require firm-specific economic interpretation. The design does not pool incomparable measures, claim causal effects or infer verified values after cessation.'),
cap('<b>Keywords:</b> voluntary disclosure; operating metrics; alternative data; nowcasting; product analytics; information asymmetry. <b>JEL:</b> G14, G17, M41.'),
h('1. Introduction'),p('Revenue is an outcome of multiple economic mechanisms: the number of customers, frequency of activity, pricing, purchase intensity, and product mix. When an issuer changes or withdraws an operating metric, analysts may lose information about those mechanisms even if financial disclosures remain intact. In this study I distinguish four problems: the value of remaining signals, the cost of losing reporting frequency, the economic meaning of reported growth, and the comparability of changing measures.'),
p('Healy and Palepu (2001) motivate the problem through information asymmetry; digital activity measures have also been investigated as economic and firm-performance indicators (Choi and Varian, 2012; Armstrong et al., 2025). My contribution is a reproducible multi-regime case study rather than a new universal estimator.'),
PageBreak(),h('2. Research design and data'),
p('I select cases for distinct disclosure regimes, availability of historical outcomes, and economically meaningful product measures. The dataset is a collection of firm-specific panels, not a balanced pool. The new issuer snapshot files preserve source URLs and metric definitions. Comparative tables published later are retrospective vintages. Netflix corporate records retain original release dates; historical Wikimedia data vintages are not independently archived.'),
table([['Case','Measurement and sample','Design'],['Meta','10 periods (2021Q4–2024Q1; nine DAU actuals)','Fixed-anchor ratio bridge; four tests'],['Netflix','37 quarter records; 468 article-month observations','Expanding-window alternative-data reconstruction'],['Roblox','3 months and 2 financial quarters','Nested information-set replay'],['Duolingo','10 quarter observations 2022–2025','Audience, engagement, paid-share ratios'],['Spotify','13 quarters 2022Q4–2025Q4','Audience, paid share, gross margin'],['DoorDash','9 quarters 2023Q4–2025Q4','Revenue growth decomposition'],['Airbnb','6 year/vintage records','Definition and historical overlap']],[94,206,180]),
p('I treat each metric and information boundary separately. For Meta, the remaining issuer measure is disclosed at earnings, whereas Netflix inputs have an assumed availability constrained pre-earnings cutoff. These models cannot be ranked on raw MAE across different scales or lead times. For Roblox, repeated estimates refer to the same quarter. The growth cases use exact logarithmic decompositions, descriptive rather than causal. No regression is fitted to the pooled heterogeneous case studies.'),
sh('Information-loss taxonomy'),p('Cessation removes routine target observations (Netflix, Meta). A change in cadence delays information without necessarily eliminating quarterly totals (Roblox). A change in scope or definition alters comparability (Meta, Airbnb). Consolidation changes the reporting perimeter (DoorDash). GrowthDNA examines whether apparently similar audience expansion is accompanied by similar monetization dynamics (Duolingo, Spotify).'),
PageBreak(),h('3. Cessation and substitution: Meta'),
p('Meta stopped regularly disclosing Facebook-specific DAU, MAU and ARPU and Family MAP beginning with Q1 2024. Family daily active people (DAP) continued to be reported. Facebook counts and Family DAP represent different entities and scopes. I investigate whether the remaining series provides a usable historical bridge, without treating their ratio as an exact share of unique people.'),
p('Let Yₜ be Facebook DAU (millions), Xₜ Family DAP, and a the Q4 2022 anchor. I conceal the next four observed Y values. The bridge estimator is Xₜ times the median Y/X over the five pre-anchor quarters. Persistence uses Yₐ. The trend benchmark extends the average quarterly change from Q4 2021 to Q4 2022. Xₜ is available at the target earnings release, so this is contemporaneous reconstruction.'),
fig('meta_bridge.png','Figure 1. Four-quarter Facebook DAU blackout with fixed pre-2023 parameters. Actuals shown only for scoring.'),
table([['Model','MAE (M)','N']]+[[{'persistence_m':'Persistence','trend_m':'Historical trend','bridge_m':'Family DAP bridge'}[z['model']],f"{z['mae_m']:.2f}",z['n']] for z in m['metrics']],[270,105,105]),
p('The bridge improves on persistence but loses to the extrapolated trend. A ratio estimated from all nine past reporting pairs produces a 2024Q1 estimate of 2,189.19M. That estimate remains unverified. This is a four-target diagnostic, not evidence of robust statistical superiority.'),
source('Meta 2023 Form 10-K','https://www.sec.gov/Archives/edgar/data/1326801/000132680124000012/meta-20231231.htm'),
PageBreak(),h('4. Alternative data: Netflix'),
p('Netflix stopped regular quarterly paid membership and average revenue per membership disclosure with Q1 2025. I construct historical one-, two- and four-quarter reporting blackouts, withholding labels after the anchor. The alternative ridge uses changes in Netflix and streaming-media Wikipedia views, with assumed seven-day publication availability, whereas a matched history model excludes the attention covariates. I refit the scaler and model only on eligible labels. The final eight quarters in 2023–2024 form the comparative evaluation.'),
fig('model_comparison.png','Figure 2. Matched one-quarter historical reconstruction, mean absolute error (millions). A related attention control and historical median outperform alternative ridge.',hmax=205),
fig('blackout_duration.png','Figure 3. Error grows over one, two and four hidden quarters; the target sample is held constant.',hmax=195),
p('The alternative specification improves on matched history ridge only modestly (4.44M versus 4.61M). A block-bootstrap interval includes zero; at four quarters error reaches 19.71M. Adding reconstructed membership to the revenue-growth forecast fails to beat lagged revenue growth (4.74 versus 3.64 percentage points MAE). I retain the full technical Netflix study separately for detailed model, cutoff, and residual calibration specifications.'),
PageBreak(),h('5. Loss of reporting frequency: Roblox'),
p('In February 2023 Roblox announced that monthly operating estimates would cease after March; quarterly disclosures would continue. I replay the last fully observed monthly reporting cycle. At each release I take the midpoint of estimated bookings ranges and project the quarter as three times the mean of available monthly midpoints. The model is deliberately transparent; a prior-quarter level is the naive benchmark.'),
fig('roblox_cadence.png','Figure 4. One quarterly target, three nested monthly information sets. The horizontal line is eventual reported Q1 2023 bookings.',hmax=216),
table([['Available information','Quarter estimate ($M)','Error ($M)','Days before Q1 report']]+[[z['period'],f"{z['estimated_quarter']:.1f}",f"{z['signed_error']:+.1f}",z['lead_days']] for z in r['monthly']],[153,123,94,110]),
p('The January report yields an estimate 84 days before the quarterly earnings release. The February information set reduces absolute error to $2.8M; including March produces $8.8M absolute error. The sum of monthly guidance bounds is $757–773M, while the final quarter reports $773.8M. Rounded monthly estimates are not exact quarter accounting or a probability interval. The three origins cannot establish reliable average accuracy, but they illustrate the timing resolution that disappeared.'),
source('Roblox Q4 2022 results and monthly cadence announcement','https://ir.roblox.com/news/news-details/2023/Roblox-Reports-Fourth-Quarter-and-Full-Year-2022-Financial-Results/default.aspx'),
PageBreak(),h('6. Product growth and paid monetization'),
p('For a business with reported audience A and paid subscriptions S, the identity Δlog S = Δlog A + Δlog(S/A) distinguishes audience expansion from changing paid share. I scale log changes by 100 and compare Q4 2024 with Q4 2025. The paid-to-MAU ratio is not cohort conversion. Duolingo uses quarterly averaged monthly activity versus end-period paid subscribers; Spotify reports its own active and premium user definitions.'),
fig('subscription_growth.png','Figure 5. Audience and paid-subscriber counts, indexed to Q1 2024 within each company.',hmax=195),
fig('paid_decomposition.png','Figure 6. Year-on-year paid subscriber log growth separates changes in reported audience and paid share.',hmax=168),
table([['Company','Audience log pts','Share log pts','Paid log pts']]+[[z['company'],f"{z['audience_log_pts']:.2f}",f"{z['share_log_pts']:+.2f}",f"{z['paid_log_pts']:.2f}"] for z in g['decomposition']],[145,113,112,110]),
p('Duolingo shows positive paid share and engagement changes; Spotify expands its paid base despite a small decline in paid share. Spotify gross margin rises from 32.2% to 33.1% in the same Q4 comparison. An audience metric alone therefore cannot describe monetization, but these descriptive identities do not identify price, retention or acquisition causally.'),
PageBreak(),h('7. Marketplace economics: DoorDash'),
p('For reported revenue R, orders O and marketplace gross order value G, R = O × (G/O) × (R/G). The arithmetic allows a log-growth decomposition into order volume, average value proxy and monetization ratio. This is a statement about reported totals, not an analysis of individual baskets or causal unit economics.'),
fig('doordash_decomposition.png','Figure 7. Reported Q4 2024 to Q4 2025 revenue log growth (100 × natural log change).'),
table([['Component','Log points']]+[[k,f'{v:+.2f}'] for k,v in [('Order volume',mp['orders']),('GOV per order',mp['gov_per_order']),('Revenue / GOV',mp['revenue_per_gov']),('Revenue growth',mp['total'])]],[350,130]),
p('Order volume dominates the decomposition. Higher average value adds to reported revenue while the revenue/GOV ratio offsets a small amount. However, DoorDash consolidated Deliveroo in Q4 2025, changing the perimeter. This decomposition therefore cannot distinguish organic user growth from acquisition effects. Acquisition-adjusted figures would require a consistent pro forma scope.'),
source('DoorDash Q4 2025 results','https://ir.doordash.com/news/news-details/2026/DoorDash-Releases-Fourth-Quarter-and-Full-Year-2025-Financial-Results/'),
PageBreak(),h('8. Definition changes: Airbnb'),
p('Airbnb previously measured Nights and Experiences Booked and later expanded the definition to Nights and Seats Booked, including seats booked for services. The 2024 and 2025 annual reports both show 492M for full-year 2024, at their published precision. The equality cannot identify the effect of adding services. It establishes only an overlap at the reported rounding level.'),
fig('airbnb_definition.png','Figure 8. Separate annual reporting vintages rather than silently splicing the changed definition.'),
p('I store each vintage together with its definition. This guards against interpreting a change in population as organic transaction growth. The registry also records the loss of Netflix and Meta metrics, Roblox frequency changes and the DoorDash perimeter break.'),
h('9. Conclusion and limitations'),
p('The cases show that remaining disclosure can be informative without outperforming a trend, that a reporting-frequency change removes actionable lead time, and that similarly growing audiences may have different monetization trajectories. When a reporting definition changes, even overlapping reported values need careful interpretation. The results are conditional on the selected case studies and small evaluation windows. None of these cases provides a validated post-discontinuation actual or a security-return test. Future work should collect independently archived external-data vintages for additional companies, pre-register multiple-horizon evaluation and compare models with appropriately matched cutoffs.'),
PageBreak(),h('References and replication'),
cap('Armstrong, C. S., Konchitchki, Y., and Zhang, B. (2025). Digital traffic, financial performance, and stock valuation. <i>The Accounting Review.</i> <link href="https://doi.org/10.2308/TAR-2023-0133">doi:10.2308/TAR-2023-0133</link>.'),
cap('Choi, H., and Varian, H. (2012). Predicting the present with Google Trends. <i>Economic Record</i>, 88, 2–9. <link href="https://doi.org/10.1111/j.1475-4932.2012.00809.x">doi:10.1111/j.1475-4932.2012.00809.x</link>.'),
cap('Healy, P. M., and Palepu, K. G. (2001). Information asymmetry, corporate disclosure, and the capital markets. <i>Journal of Accounting and Economics</i>, 31, 405–440. <link href="https://doi.org/10.1016/S0165-4101(01)00018-0">doi:10.1016/S0165-4101(01)00018-0</link>.'),
sh('Selected primary evidence')]
for label,url in [
('Meta, 2023 annual report','https://www.sec.gov/Archives/edgar/data/1326801/000132680124000012/meta-20231231.htm'),
('Netflix, Q4 2024 shareholder letter','https://www.sec.gov/Archives/edgar/data/1065280/000106528025000033/ex991_q424.htm'),
('Roblox, March 2023 key metrics','https://www.sec.gov/Archives/edgar/data/1315098/000131509823000065/rblx-20230417xexhibit991.htm'),
('Roblox, first-quarter 2023 earnings','https://ir.roblox.com/news/news-details/2023/Roblox-Reports-First-Quarter-2023-Financial-Results/default.aspx'),
('Spotify, Q4 2025 earnings exhibit','https://www.sec.gov/Archives/edgar/data/1639920/000114036126004482/ef20065075_ex99-1.htm'),
('Duolingo, Q4 2025 shareholder letter','https://www.sec.gov/Archives/edgar/data/1562088/000162828026012513/q4fy25duolingo12-31x25shar.htm'),
('DoorDash, Q4 2025 earnings','https://ir.doordash.com/news/news-details/2026/DoorDash-Releases-Fourth-Quarter-and-Full-Year-2025-Financial-Results/'),
('Airbnb, 2024 annual report','https://www.sec.gov/Archives/edgar/data/1559720/000155972025000010/abnb-20241231.htm'),
('Airbnb, 2025 annual report','https://www.sec.gov/Archives/edgar/data/1559720/000155972026000004/abnb-20251231.htm')]:
 flow.append(cap(f'<link href="{url}" color="#245e50">{label}</link>'))
flow.extend([sh('Replication materials'),p('All numerical data, the complete issuer-source registry, comparative analysis code, chart data, original Netflix modeling code and detailed experimental results are available in the public <link href="https://github.com/Thizisfranklin/OUTSIDEIN" color="#245e50">OutsideIn repository</link>. The individual source links are in each data/comparative CSV. The paper is a working paper, not a peer-reviewed publication.')])
pdf('OutsideIn_Technical_Paper.pdf',flow)
memo=[Paragraph('OutsideIn',tit),Paragraph('Comparative research memorandum<br/>Franklin Osualaaham • December 2026',auth),
h('Research question'),p('Can an outside researcher reconstruct product performance once reporting changes? What does reported growth actually measure? Seven issuer case studies test different disclosure regimes.'),
table([['Case','Finding'],['Meta','Family DAP bridge: 45.49M MAE versus 31.25M trend MAE.'],['Netflix','Attention ridge: 4.44M vs history ridge 4.61M; simpler controls beat both.'],['Roblox','January monthly disclosure preceded Q1 report by 84 days.'],['Duolingo / Spotify','Paid share rises for Duolingo, declines slightly for Spotify.'],['DoorDash','Order volume dominates reported growth; acquisition changes perimeter.'],['Airbnb','2024 overlap at 492M rounded; expanded definition includes services.']],[110,370]),
h('Implication'),p('Information loss is a measurement problem first and a forecasting problem second. Case-specific definitions, matching release cutoffs, baseline comparisons and explicit uncertainty matter more than complex models. The sample does not validate undisclosed actuals or prove economic causality.'),
cap('Sources and replication: public issuer reports, Wikimedia historical attention data, data/comparative source registry and OutsideIn experimental outputs.')]
pdf('OutsideIn_Investment_Memo.pdf',memo)
