# OutsideIn
**Reconstructing Hidden Corporate Performance Through Alternative Data, Product Intelligence and Point-in-Time Quantitative Modeling**

Independent research portfolio project for Franklin Osualaaham. The system studies what happens when an observable corporate KPI disappears. It uses real Netflix disclosures and Wikimedia monthly article pageviews, not synthetic data, to simulate historical disclosure blackouts.

## Main results (2023Q1–2024Q4, eight final quarters)
| Model/experiment | MAE |
|---|---:|
| One-quarter alternative ridge | 4.44M memberships |
| Matched history ridge | 4.61M |
| Historical median | 4.33M |
| Related/broad attention control | 4.06M |
| Four-quarter alternative ridge | 19.71M |
| Next-quarter revenue growth, lag-growth benchmark | 3.64 pp |
| Revenue + attention + reconstructed KPI | 4.74 pp |

The 3.6% improvement against matched ridge is modest and not robust against simple/comparator models. One-quarter empirical bands captured only 5 of 8 target outcomes; Q4 2024 missed by 11.27M with no range or error-doubling warning. No regular 2025Q1 actual; the estimate is not a reported result. No investment return claim.

## Start here
Open `frontend/replay.html` directly in a modern browser (offline, no account or keys). Choose research quarter, blackout length, assumed source publication delay and candidate signal combination. Inspect source and forecast bands; press Reveal for historical reported outcome. In 2025Q1 reveal is disabled. The standalone replay embeds data client-side and is a demonstration, not security/holdout enforcement. Run the API below if you need endpoint controls.

## Reproduce offline
Requires Python 3.11+ (tested in supplied environment). On Windows PowerShell:
```
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m src.model
python -m src.store
python -m src.figures
python -m src.publish
python -m unittest discover -s tests -v
python -m uvicorn api.main:app --reload
```
On macOS/Linux activate with `source .venv/bin/activate`. Navigate to http://127.0.0.1:8000. API docs http://127.0.0.1:8000/docs. Query `/api/replay?quarter=2024Q4&h=1&lag=7&reveal=false`. SQL examples in sql/replay.sql; database in data/processed/outsidein.sqlite. A Dockerfile and CI workflow are included; cloud deployment/CI run not verified.

## Re-acquire public inputs (optional)
Offline snapshots are authoritative for the presented results. To independently regenerate acquisition and extraction, set SEC_USER_AGENT to your project name and actual contact email as required by SEC and Wikimedia. Use a fresh copy of this repository to avoid overwriting the frozen dataset; compare hashes and output.
```
python -m src.acquire
python -m src.prepare
python -m src.forensics
python -m src.model
python -m src.store
```
Full corporate HTML is deliberately excluded from the archive; acquisition script reproduces the requests. Wikimedia raw JSON and extracted numerical snapshots included. If source bytes change, investigate rather than assuming identical vintage. SEC metadata links in data/metadata/filings.csv. All served data is aggregated, no personal records.

## Research components
- **BlindSpot:** 1, 2, 4 quarters of hidden KPI, as-of anchor and trained comparison.
- **GrowthDNA:** attention vs net additions and next-quarter consolidated revenue growth.
- **MetricForensics:** reviewed source-linked announcement events, broad vs scoped text rules.
- **SignalDecay:** lag stress tests, prior residual bands, heuristic flags, failure analysis.
- **Research Replay:** interactive offline HTML and SQLite/FastAPI retrieval.

## Repository map
`src/` reusable ingestion, preparation, modeling, forensics, storage, figures, publication.
`data/` source registry, hashes, extracted corporate, raw Wikimedia, feature and disclosure tables, SQLite.
`experiments/` frozen protocol, forecast and evaluation CSVs, test logs.
`notebooks/` executable analysis and interpretation.
`frontend/` self-contained replay application, rebuild template.
`api/`, `sql/`, `tests/`, `.github/workflows/` serving/querying/testing.
`reports/`, `presentations/`, `figures/`, `documentation/`, `learning/` publications, methods, architecture and education.

## Key limitations
Wikimedia counts represent English-language public attention, not global product activity. Historical proxy vintages/exact release timestamps not verified; seven-day assumption and 30-day sensitivity. Netflix is one selected company, 36 reported targets, no external validation. Model errors and intervals grow with blackout duration. Text classification uses an in-sample candidate convenience set (no full-corpus recall). No real investment recommendations or profitability claims.

See documentation/LITERATURE.md, DATA_DICTIONARY.md, DECISIONS.md and ARCHITECTURE.md. Technical paper and memo include evidence; presentation includes editable charts and notes. Read learning/Understanding_OutsideIn.md before using results in interviews. No implied endorsement by UTA, employers or any investment firm.
