# OutsideIn
**Researching the economics of digital businesses when operating information disappears.**

What happens when a company stops telling investors how its product is performing?

I built OutsideIn to investigate the gap between what a business actually measures and what outside researchers can see. My focus is on operating metrics: users, subscriptions, bookings, transactions and engagement. These measurements are often closer to the product than revenue alone.

[**Explore the research dashboard**](https://outsidein-research-franklin.munachisoosualaaham.chatgpt.site) · [Working paper](reports/OutsideIn_Technical_Paper.pdf) · [Research talk (PDF)](presentations/OutsideIn_Executive.pdf) · [PowerPoint](https://outsidein-research-franklin.munachisoosualaaham.chatgpt.site/presentations/OutsideIn_Executive.pptx) · [Research memo](reports/OutsideIn_Investment_Memo.pdf)

## What I investigated

I examine different kinds of information loss across seven businesses. Each case uses its own operating unit and disclosure regime; I do not pool unlike user counts into a single prediction model.

| Company | Research question | Completed analysis |
|---|---|---|
| **Meta** | Can the remaining Family of Apps metric recover missing Facebook DAUs? | Frozen-history bridge, trend and persistence evaluation |
| **Netflix** | Can public digital attention recover undisclosed subscribers? | Alternative-data blackout forecasts, benchmarks, uncertainty, revenue evaluation |
| **Roblox** | How much information is lost when monthly disclosures end? | Historical monthly-to-quarter bookings replay |
| **Duolingo** | Does growth reflect deeper engagement and a larger paid base? | DAU/MAU, subscriber share and growth decomposition |
| **Spotify** | Does audience growth translate into monetization? | Paid-share, gross-margin and subscription growth analysis |
| **Airbnb** | Can a changed metric definition be compared historically? | Original and subsequent reporting vintages, overlap check |
| **DoorDash** | How much revenue growth comes from order volume, order value or monetization? | Log decomposition, acquisition/perimeter caveat |

## The five layers

| Layer | What it does |
|---|---|
| BlindSpot | Reconstruct missing operating metrics using eligible information and benchmark the estimates. |
| GrowthDNA | Separate audience growth, engagement, paid share, transaction value and monetization. |
| MetricForensics | Trace discontinued, redefined and replacement KPIs to original issuer disclosures. |
| SignalDecay | Measure errors as reporting gaps grow and examine the loss of disclosure frequency. |
| Research Replay | Revisit a historical information set, make an estimate and reveal subsequent evidence. |

## Selected results

### 1. Loss of reporting: Meta and Netflix

![Meta fixed-anchor disclosure bridge](figures/meta_bridge.png)

With Facebook DAUs concealed for 2023, the retained Family DAP ratio bridge reduces error against persistence, but loses to a simple extrapolated trend (45.49M vs 31.25M MAE, four quarters). Family DAP is a contemporaneous **issuer** metric, not alternative data. After routine Facebook DAU reporting ends, the 2024Q1 estimate is unscored.

In the separate Netflix experiment, Wikipedia attention produces 4.44M MAE versus 4.61M for matched history-only ridge; two simpler/control models perform better. Four-quarter error grows to 19.71M. See the [full Netflix case study](reports/OutsideIn_Netflix_Case.pdf).

### 2. Reporting frequency: Roblox

![Historical monthly bookings replay](figures/roblox_cadence.png)

The January 2023 estimate was available 84 days before Q1 reporting. Replaying the first three monthly disclosures gives estimates of $807M, $771M and $765M, against $773.8M reported for the quarter. These are three origins for one quarter, not three independent tests.

### 3. Growth quality: Duolingo and Spotify

![Indexed audience and paid subscription growth](figures/subscription_growth.png)

For Q4 2024 to Q4 2025, I decompose paid growth into audience growth and changes in the paid-to-MAU ratio. Duolingo's ratio increased from 8.14% to 9.17%; Spotify's declined from 38.96% to 38.62% even as its paid base grew. Different businesses and metric definitions prevent interpreting these as comparable individual conversion rates.

### 4. Marketplace economics: DoorDash and Airbnb

![DoorDash growth decomposition](figures/doordash_decomposition.png)

The DoorDash Q4 2025 revenue growth decomposition shows that order volume dominates, with higher value per order and a small negative change in revenue/GOV. Deliveroo's consolidation is a perimeter change; this is not an organic growth attribution.

Airbnb's reported 2024 booked-unit total is 492M in both annual vintages at published rounding, despite expanding the definition to include services. Equal rounded totals are not proof of exact comparability.

## Evidence and reproducibility

The expanded comparative dataset uses issuer snapshots rather than simulated company observations: 10 Meta periods (9 with a reported Facebook DAU), 13 Spotify quarters, 10 Duolingo quarters, 9 DoorDash quarters, 6 Airbnb year/vintage records, 3 Roblox monthly disclosures and 2 quarterly releases. The existing Netflix dataset has 37 quarter records and 468 monthly public attention observations.

- [Comparative data and attached source links](data/comparative/)
- [Comparative methodology and definitions](documentation/COMPARATIVE_METHODS.md)
- [Research outputs](experiments/comparative_results.json)
- [Original alternative-data experiment](experiments/protocol.md)
- [Literature and data sources](documentation/LITERATURE.md)

**Tools:** Python, pandas, NumPy, scikit-learn, Matplotlib, SQL, SQLite, Jupyter, FastAPI, HTML, JavaScript, SEC EDGAR, Wikimedia Analytics API, GitHub Actions, Docker.

Run locally with Python 3.11+:

```bash
pip install -r requirements.txt
python -m src.model
python -m src.store
python -m src.figures
python -m src.comparative
python -m src.publish
python -m src.publish_comparative
python -m unittest discover -s tests -v
python -m src.site
python -m http.server 8080 --directory dist
```

The hosted dashboard is a frozen static snapshot. FastAPI and the original Netflix replay also run locally with `python -m uvicorn api.main:app --reload`.

## Limits

Netflix and Meta are historical concealment exercises with distinct information cutoffs. Roblox is a single-quarter reporting-frequency case; the other comparisons are descriptive accounting identities and disclosure analysis. The study does not establish causal effects, a validated post-discontinuation actual, investment returns or independently archived historical proxy vintages.

**Franklin Osualaaham** · Independent research project
