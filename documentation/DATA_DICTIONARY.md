# Data dictionary and lineage

All numeric membership/revenue figures are copied from original SEC earnings-summary tables via deterministic extraction. Numeric-only source snapshot has no fabricated values. Source retrieval occurred Dec 29, 2026; per-file hashes verify the acquired content. Revisions may occur after acquisition, so preserve snapshot.
 
## Source registry
| ID | Data | Coverage | Unit / availability | Legal / quality note |
|---|---|---|---|---|
| SEC | Netflix original 8-K earnings exhibits, EDGAR submissions CIK 1065280 | 2016Q1-2025Q1 | Millions paid memberships and USD millions; filing-date and acceptance timestamp | Publicly inspectable, original issuer figures; data extracted rather than reproducing filings. Links and SHA-256 in corporate.csv/filings.csv. |
| WIKI | Wikimedia Analytics API, en.wikipedia.org, all-access, agent=user, article monthly | 2015-07 to 2025-03; Netflix, Streaming_media, Spotify, Wikipedia | Counts; observed month end; assumed available +7 days or +30 stress | CC0; English site, not unique users, duplicates visits, article title/redirect effects, behavior changes, not original vintages. |
| FORENSICS | Original SEC letter paragraphs | 2018-2025 candidates | Manually reviewed paraphrases, date, text hash | Convenience set, no corpus-level recall. |
 
## data/processed/corporate.csv (one company-quarter)
- company, quarter: primary key; string quarter YYYYQn.
- period_end: calendar quarter end. disclosure_date and available_date: original filing date, daily resolution, conservative cutoff strictly earlier. accepted: SEC acceptance timestamp including timezone. source: absolute SEC exhibit URL. accession: EDGAR accession; source_hash SHA-256.
- members_m: paid global streaming memberships at period end, millions, rounded to 0.01M from earnings table, excludes free trials. Missing 2025Q1 intentionally.
- revenue_usd_m: consolidated revenue in millions, including historical DVD business where applicable. Missing in 2016 because an inconsistent streaming-only row is not substituted. 2017Q1 onward 33 observed.
- operating_income_usd_m: reported operating income in USD millions, 2017Q1 onward when present. Not a forecast target.
- next_members_guidance_m: prior issuer's next quarter forecast, when available. Missing from Q4 2022 onwards (guide discontinued).
 
## data/processed/pageviews.csv
- article, month: unique key. period_end: calendar month end.
- availability_assumed: month-end +7 days; NOT known original publication timestamp. sensitivity calculated in feature builder.
- views: user-classified page requests, not unique individuals or purchases. source is exact API query, source_hash hashes response. vintage_status explicitly marks snapshot.
 
## features.csv (origin × h × lag)
i and anchor_i: ordered quarter index. cutoff: 10 days after target end before release. anchor_quarter, anchor_disclosure, anchor_m and anchor_source define last allowed corporate label. actual_m/actual_change/disclosure_date/source are evaluation-only fields. prev_change: observed h-quarter cumulative additions ending at anchor. lag_rev_yoy: anchor year-over-year consolidated revenue growth in %, only where defined. season_sin/cos: quarter cyclical coding. netflix_yoy, streaming_yoy, wikipedia_yoy, spotify_yoy: log ratio of matched-month sums across one year. netflix_views: observed summed count. netflix_spike_fraction: largest month share of observed sum. months_used and last_proxy_assumed_available: audit trail. seasonal_change: h-quarter change a year earlier, only when known. next_guidance: anchor guidance for h=1. alpha fixed 10.
 
## forecasts.csv
Extends features with model, train_n, prediction pred_m and pred_change, signed error (estimate - actual), abs_error, empirical lower/upper lo_m/hi_m, prior calibration_n, range_flag, error_flag, uncertainty_status, phase. Unverified rows have missing actual/error. Intervals are empirical retrospective, not guaranteed. Error flag uses last 4 revealed absolute errors vs mean earlier revealed errors, threshold ×2. Review flag if interval radius >5M, proxy outside historical training range or error deterioration. Thresholds illustrative.
 
## metrics.csv, revenue*.csv
Metrics grouped horizon, availability lag, phase and model; n is matched observations. MAE_m/RMSE_m/bias_m in millions; relative_MAE vs persistence (not textbook MASE); interval_n/coverage and mean_interval_width_m. Direction accuracy sign of predicted cumulative change vs actual sign. Revenue forecast y = next-quarter revenue YoY growth %, error_pp estimate minus actual in percentage points, MAE_pp. Origins with insufficient rows missing by design.
 
## metric_forensics.csv
Company, disclosure_date/quarter, KPI, category, evidence_summary (paraphrase), source, paragraph SHA-256, gold/manual label, keyword/scoped rule predictions, numerical_impact not identified, review status. Changes in affected populations/segments described in paraphrases. Rule score is in-sample candidate-level.
 
## Lineage and re-acquisition
EDGAR metadata → 8-K exhibit → summary table selection and original date → corporate CSV. Wikimedia API response → monthly observations → assumed availability filter → matched-month log ratios. Scenario frame → filtered training rows → train-only scaling → ridge and baselines → earlier-revealed residual bands → metrics → SQLite and HTML/API → figures and PDFs. All final empirical artifacts can be regenerated offline from included numerical snapshots; source re-acquisition needs network and contact header. Existing source URLs/hashes are recorded, not overwritten by the offline procedure. Never overwrite curated data before comparing a fresh acquisition with snapshot. 
