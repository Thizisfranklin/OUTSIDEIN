# OutsideIn

### What happens when a company stops telling investors how its product is performing?

A financial statement can reveal revenue without revealing how many customers are paying, how frequently they use a product, or whether growth comes from acquisition, retention, pricing or a change in the way a metric is defined. Those distinctions matter: two companies can report similar revenue growth while their underlying businesses evolve very differently.

I started OutsideIn to investigate whether an analyst can recover some of that lost information from outside the company. Rather than predict a stock price, I ask whether observable digital activity contains incremental information about a hidden operating metric, whether that metric helps explain future financial performance, and where those relationships break down.

Netflix provides a natural starting point. It announced in April 2024 that it would stop regularly publishing quarterly membership and average revenue per membership figures beginning with Q1 2025. Its past disclosures provide ground truth for an experiment: **what would I have estimated if those historical figures had already been unavailable?** The actual post-discontinuation KPI cannot be scored against an undisclosed result.

**[Explore the live research dashboard](https://outsidein-research-franklin.munachisoosualaaham.chatgpt.site)** · [Working paper (PDF)](reports/OutsideIn_Technical_Paper.pdf) · [Research memo (PDF)](reports/OutsideIn_Investment_Memo.pdf) · [View the research talk (PDF)](presentations/OutsideIn_Executive.pdf) · [Download PowerPoint](https://outsidein-research-franklin.munachisoosualaaham.chatgpt.site/presentations/OutsideIn_Executive.pptx)

## The five research layers

| Component | Question | What I implemented |
|---|---|---|
| **BlindSpot** | Can I reconstruct a missing operating KPI? | Historical disclosure blackouts, 1-, 2- and 4-quarter horizons, expanding-window ridge regression and matched historical benchmarks. |
| **GrowthDNA** | Does attention become economically meaningful growth? | Compared public attention with net membership additions and evaluated its incremental value in predicting next-quarter revenue growth. |
| **MetricForensics** | Has the company changed what it measures, or only what it reports? | Source-linked disclosure change registry and a reviewed rule-based text extraction experiment. |
| **SignalDecay** | When do external signals stop being reliable? | Publication-delay stress tests, historical residual calibration, range and error-deterioration flags, adverse-case analysis. |
| **Research Replay** | What could a researcher have known at a specific historical cutoff? | Interactive forecast comparison, signal selection, disclosure history, uncertainty and controlled reveal of the later reported result. |

These are not five stand-alone dashboards. A reporting change identifies a missing target; reconstruction estimates it; GrowthDNA tests whether the resulting estimate is economically useful; SignalDecay evaluates whether its predictive relationship is stable; Research Replay makes the complete experiment inspectable.

## Research sample and company selection

I examined several product business models before isolating the first empirical case.

| Company | Operating metric / economic relationship | Scope |
|---|---|---|
| **Netflix** | Paid memberships, monetization and revenue; discontinued routine KPI reporting | Full historical reconstruction and financial evaluation |
| Spotify | Active users, premium subscriptions, revenue | Candidate / related attention control |
| Roblox | Active users, engagement, paying users and bookings | Disclosure screen |
| DoorDash | Order volume, marketplace gross order value and revenue | Disclosure screen |
| Duolingo | Engagement and paid conversion | Conceptual candidate |
| Airbnb, Uber, Shopify, Pinterest, Reddit | Marketplace activity, merchant volume or advertising-supported engagement | Conceptual candidates |

I selected Netflix because it has a documented discontinuation and a sufficiently long, source-verifiable KPI history. The other firms' operating metrics have different economic meanings and were not pooled into the model. See the [company selection and literature review](documentation/LITERATURE.md) for the source links and screening criteria.

The dataset contains 37 Netflix quarterly records (36 reported membership observations, Q1 2016 through Q4 2024, plus Q1 2025 financial/disclosure record) and 468 monthly observations across four English Wikipedia articles (Netflix, Streaming media, Spotify and Wikipedia). Each corporate observation is tied to its original SEC filing. Public article traffic measures attention, not actual viewing, active users or paid subscriptions.

## Experimental design

I simulate a historical loss of reporting rather than randomly split a time series. For a target quarter, I select the last observable KPI at a one-, two- or four-quarter anchor, freeze its financial information, withhold the intervening KPI outcomes, and forecast cumulative membership change. The research cutoff is 10 days after quarter-end and precedes the earnings announcement. Proxy months enter only if they satisfy an assumed 7-day availability lag; a 30-day lag is a stress test. Historical Wikimedia data vintages are not independently available.

For each origin I refit the scaler and ridge regression only on eligible historical labels. I compare alternatives on the same final eight quarters, 2023–2024, against persistence, median growth, seasonal history, matched ridge regression without attention and a related/broad attention control. The target actual is revealed after the prediction. I calculate MAE, RMSE, signed bias, empirical interval coverage and a paired block-bootstrap sensitivity interval.

![Historical blackout reconstruction](figures/reconstruction.png)

## Results: the limits of observing a company from outside

| Final evaluation | MAE (million paid memberships) |
|---|---:|
| Attention control ridge | 4.06 |
| Historical median | 4.33 |
| Alternative-data ridge | 4.44 |
| Matched historical-only ridge | 4.61 |
| Persistence | 8.86 |

The alternative model reduced MAE by approximately 3.6% versus the matched historical-only specification, but the historical median and related attention control did better. The exploratory block-bootstrap interval for the difference includes zero. This is not robust evidence that the target-specific attention data adds information.

![One-quarter model comparison](figures/model_comparison.png)

The practical problem is worse across longer reporting gaps. The alternative-data model's average error rose from 4.44 million memberships with one hidden quarter to 19.71 million with four. At Q4 2024, it underestimated the reported membership base by 11.27 million, without either warning flag triggering. The nominal 80% empirical one-quarter band captured only five of eight outcomes.

![Blackout duration comparison](figures/blackout_duration.png)

GrowthDNA produced a similarly important negative result: the next-quarter revenue growth benchmark (lagged revenue growth) achieved 3.64 percentage-point MAE, compared with 4.74 for the specification adding alternative signals and reconstructed membership. More product-attention data did not necessarily improve financial forecasts.

My conclusion is that public attention proxies can be useful research inputs but are not a reliable replacement for direct business measurements. The single-company design, eight final periods and uncertain proxy vintages constrain the inference. I do not claim a verified Q1 2025 membership count, a causal effect or an investment return.

## Technology stack

| Area | Tools |
|---|---|
| Collection and structured extraction | Python, urllib, lxml, SEC EDGAR, Wikimedia Analytics API |
| Data processing | pandas, NumPy, CSV, JSON, SQLite, SQL |
| Modeling and experimental evaluation | scikit-learn (StandardScaler, Ridge), NumPy, expanding-window evaluation, residual quantiles, block bootstrap |
| Data exploration and visualization | Jupyter, Matplotlib, HTML, CSS, JavaScript |
| Research Replay and serving | FastAPI, Uvicorn, SQLite |
| Engineering | Git, GitHub Actions, Docker, unittest |

The small sample makes deep neural networks and complex ensemble models difficult to validate. I use fixed regularized linear models and transparent baselines instead.

## Reproduce the research

```bash
python -m venv .venv
# macOS/Linux: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m src.model
python -m src.store
python -m src.figures
python -m src.publish
python -m unittest discover -s tests -v
python -m uvicorn api.main:app --reload
```

The frozen data is sufficient for the experiments. Open `http://127.0.0.1:8000` for the local research replay or open `frontend/replay.html` directly in a browser. API documentation is available at `/docs`. The standalone app stores actuals in client-side data; its reveal is a research interface, not an enforced holdout boundary.

For the public-facing static dashboard, run `python -m src.site` followed by `python -m http.server 8080 --directory dist` and visit `http://localhost:8080`. The hosted version is a static snapshot; the FastAPI service can be run locally.

For independent data acquisition, set `SEC_USER_AGENT` to an actual contact name and email, then execute `python -m src.acquire`, `python -m src.prepare`, and `python -m src.forensics` in a fresh checkout. Source hashes and filing links are retained; full issuer HTML is not redistributed. Acquisition at a later date may return revised source bytes.

## Repository

- [Research publications](reports/) — working paper and memo.
- [Presentation](presentations/) — research talk.
- [Research notebooks](notebooks/) — data, blackouts, growth and text evidence.
- [Data and provenance](data/) — numerical snapshots, source manifests and SQLite database.
- [Experiments](experiments/) — evaluation protocol, forecasts, comparative results and uncertainty.
- [Research software](src/) — acquisition, extraction, models, storage and figures.
- [Application](frontend/) and [API](api/) — interactive research replay and query service.
- [Methods and sources](documentation/) — data dictionary, literature, company selection and system architecture.

**Author:** Franklin Osualaaham · Independent research project
