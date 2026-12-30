# Understanding OutsideIn: from first principles to research defense

## 1. Why this study matters
Public companies give investors a partial view of their business. An operating KPI, such as paid memberships, can stop being reported even while revenue remains public. Financial reporting is not a complete observation of product behavior. OutsideIn tests whether publicly available, dated attention data can help reconstruct a missing internal business metric. It is an independent historical study, not an access mechanism for private company data or a trading strategy.

**Example:** Netflix reported 301.63 million paid memberships for Q4 2024. OutsideIn simulated hiding that figure and predicted 290.36 million. The 11.27 million miss is a concrete example of proxy risk. The evidence does not support treating Wikipedia readers as subscribers.

## 2. Read the data and define units
Start in `data/processed/corporate.csv`. A quarter identifies a measurement period, while disclosure_date identifies when an outside researcher could have seen the published value. Membership is millions; revenue is millions of US dollars; growth is percentage points where specified. Open `data/processed/pageviews.csv` and notice that views are an aggregate count, not unique people or subscriptions. Four articles form targeted and control signals.

```python
import pandas as pd
c = pd.read_csv("data/processed/corporate.csv")
print(c.tail())
v = pd.read_csv("data/processed/pageviews.csv")
print(v.head())
```

A snapshot is a frozen extraction. Look in `data/metadata/filings.csv` for the filing link, original accepted time and SHA-256. Compare the public source to the number. Hashes detect byte changes; they do not prove the historical vendor snapshot existed at a particular time.

## 3. What "as of" means
At each target quarter, move the observation anchor back one, two or four quarters. Hide every subsequent reported membership from the model. The forecast cutoff is ten days after the target quarter ends and before the initial earnings release. Include only proxy months assumed available by the cutoff. Seven days after month-end is a modeling assumption, not audited release history; use 30 days to test sensitivity. Do not use final outcomes, corrected data from the future, or statistics computed across all dates to fit training transformations. This is why data preparation is more consequential than model complexity.

Try opening `features.csv` and checking `anchor_quarter`, `anchor_disclosure`, `cutoff` and `last_proxy_assumed_available`. For Q4 2024 at a four-quarter blackout, the anchor is Q4 2023. The hidden labels cannot become training examples until they are permitted by the scenario. The forecast is cumulative change plus that anchor.

## 4. Modeling without mystery
Persistence predicts the anchor itself. A median benchmark predicts a typical historical cumulative change. A seasonal baseline uses comparable past growth. A ridge regression minimizes squared training errors plus a penalty on coefficient magnitude. Standardization uses the training subset, so variables with different scales are more comparable. Alpha is deliberately fixed at 10 rather than optimized on the eight final observations.

The alternative and historical ridge models share valid origins. Incremental value means measuring the difference between those two models; comparing a complex model only with persistence would overstate its contribution. Related and broad attention controls test whether the apparent value is specific to the target signal.

Read `src/model.py` and identify the scaler, fit call, feature lists, training dates and predictions. Do not substitute a random train/test split; time ordering is the central experiment.

## 5. Evaluate and interpret
```python
m = pd.read_csv("experiments/metrics.csv")
print(m.query("phase == 'final' and h == 1 and lag_days == 7")
      [["model","n","MAE_m","RMSE_m","bias_m","coverage"]])
```
MAE is mean absolute error and has the target's unit. RMSE penalizes large misses more. Bias measures signed forecast error; negative bias means underestimation. Relative MAE compares errors to the persistence benchmark, not a return. The alternative ridge MAE is 4.44M against 4.61M matched history. The median and control are better, and the exploratory paired block bootstrap interval crosses zero. This is not robust outperformance.

With eight final origins, differences may arise from a small number of quarters, especially the pandemic and later growth regimes. The bootstrap keeps adjacent errors in blocks as a sensitivity check, not a precise proof of significance. Four-quarter scenarios are harder: alternative MAE 19.71M, median 10.59M.

## 6. Uncertainty and monitoring
A point estimate is not an interval. Use already available historical absolute errors and an empirical quantile to create a residual band. If fewer than five past errors are available, return no calibrated interval. A nominal 80% band captured just five of eight final one-quarter outcomes. It is a historical diagnostic, not a guarantee of 80% future coverage. Increasing the publication delay removes some recent evidence. Two simple drift/error flags fail to warn for the large Q4 2024 miss: monitoring is useful but insufficient.

## 7. GrowthDNA and MetricForensics
GrowthDNA asks whether attention and reconstructed membership improve next-quarter revenue growth estimates. A simple lagged revenue growth benchmark has 3.64 percentage-point MAE, against 4.74 for the model with reconstructed KPI. Pricing, geography, advertising, plan mix and exchange rates interrupt a simple subscriber-to-revenue mapping. No causal identification was attempted.

MetricForensics separates reporting policy changes from operating changes. Candidate paragraphs were manually reviewed; six positive and five negative examples. A scoped rule recognized the six positives with no false positives in that small candidate set. Because this is in-sample and candidate-selected, it cannot establish full-corpus recall or generalization across companies. Follow source links in `metric_forensics.csv` rather than treating the rule as unquestionable.

## 8. Engineering and product
The pipeline builds CSVs, SQLite tables, reproducible charts, technical PDFs and an offline replay. Open replay.html and predict before pressing Reveal. The bundled client is a transparent demonstration, not true data secrecy; the API provides a cleaner retrieval boundary. SQL tables are point-in-time study outputs. Use the query samples to check assumptions and compare errors. No paid service or live credentials are required to use frozen outputs.

## 9. Practice in stages
1. Open replay.html and recreate the Q4 2024 miss. Note what evidence is visible before reveal.
2. Compute the absolute error yourself. Answer: |290.36 - 301.63| = 11.27 million (rounded).
3. Calculate the improvement over matched history. Answer: (4.6066 - 4.4412)/4.6066 = 3.59%. Is this superiority to all benchmarks? No.
4. Compare 7 and 30 days. Answer: one-quarter alternative MAE increases from 4.44M to 4.58M.
5. Explain why a four-quarter scenario cannot train on interim outcomes. Answer: they are logically unavailable in a simulated reporting blackout.
6. Inspect a forensic event and distinguish disclosure date from the effective quarter.
7. Run the three notebooks, change a hypothesis in a copy, compare a new development result and document the choice before seeing the final period.
8. Rebuild the database, run the Python tests, and check one API response with reveal off.
9. Propose a second company. Identify a discontinued KPI, a historical disclosure source, a defensible alternative series, units and actual availability dates. Do not select based on a favorable test score.
10. Advanced extension: obtain licensed historical proxy vintages, extend to several firms, hold out firms and dates, pre-register controls, evaluate prospective predictions and coverage. Only then assess an investable signal with costs and a separate backtest.

## 10. Study order
- Day 1: replay, memo, study question and data dictionary.
- Day 2: source registry, as-of feature gate, notebook 1.
- Day 3: baseline/ridge mathematics, notebook 2, tests.
- Day 4: uncertainty, bootstrap and the failure quarter.
- Day 5: GrowthDNA and forensics, notebook 3.
- Day 6: SQL/API and architecture; rebuild the outputs.
- Day 7: technical paper, 13-slide deck and honest interview practice. Be prepared to explain the negative result first.
