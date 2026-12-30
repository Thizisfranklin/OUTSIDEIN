# Career preparation (drafts; verify personal contributions before use)

These examples describe measured repository results. Franklin should claim only work he personally performed, can reproduce and can defend. No employer engagement, academic affiliation, live investment decision or trading returns are implied. If AI-assisted, disclose that when appropriate; do not represent the repository as unaided research.

## Role-targeted resume bullet options
**Alternative data scientist**
- Built an availability-constrained historical reconstruction study from 37 Netflix quarterly records and 468 monthly Wikipedia article-view observations, comparing 1-, 2- and 4-quarter reporting gaps.
- Evaluated target-specific and related attention signals against matched ridge, median and persistence baselines; identified weak incremental value and an 11.27M membership forecast miss.

**Product data scientist**
- Investigated whether observable digital attention could explain hidden product adoption and improve next-quarter monetization forecasts; identified limitations of attention as a product-growth proxy.
- Designed a source-linked research replay for comparing historical estimates, revealable outcomes, uncertainty and disclosure regime changes.

**Quantitative researcher**
- Implemented expanding-window ridge with blackout-specific label eligibility, matched controls and chronological evaluation across eight final quarters.
- Quantified horizon degradation, historical residual coverage and paired block-bootstrap uncertainty; found no robust evidence for an incremental-signal hypothesis.

**Machine learning engineer / data scientist**
- Developed a modular Python pipeline for source extraction, as-of feature engineering, reproducible training, calibration and SQLite-backed retrieval.
- Validated data boundaries and model invariants with nine unit tests; provided reproducible figures and an offline interactive analysis application.

**Data analyst / business intelligence**
- Consolidated source-linked operating and revenue metrics into a queryable data model to identify historical KPI-reporting changes and compare forecast performance across conditions.
- Produced an executive memo and editable 13-slide presentation explaining the limits of public attention proxies, model error and reporting risk.

## 30-second pitch
OutsideIn asks whether public digital attention signals can reconstruct a company KPI after management stops reporting it. I study Netflix as a case, hide its historical membership disclosures and compare alternative-data ridge models with simpler benchmarks. The signal slightly improves on a matched model but loses to simple controls, highlighting how easily a proxy can look useful without robust incremental value.

## 60-second pitch
Netflix stopped regular membership reporting in 2025. OutsideIn asks what an analyst could realistically infer from public historical disclosures and dated Wikipedia attention signals. The project constructs a historical replay, simulating one-to-four-quarter reporting blackouts and using only labels available at the last disclosure anchor. On eight final quarters, alternative ridge achieves 4.44M membership MAE against 4.61M for matched historical ridge. But a median and a related attention control do better. I can demonstrate the biggest miss, explain why uncertainty grows with longer gaps, and show the decision not to treat the alternative signal as reliable operating truth.

## 2-minute pitch
Start with the business risk: when a KPI disappears, an analyst loses direct visibility into product growth. OutsideIn tests a realistic, transparent workflow rather than promising a number that cannot be verified. The case uses original SEC earnings letters and aggregate Wikimedia monthly pageviews. Each historical target is simulated as of a known cutoff, with a fixed publication-lag assumption and blackout-specific anchor. Fixed ridge models share the same eligible origins and compare with simple baselines and placebo-like attention controls. The eight held-back-in-time target quarters reveal only a modest 3.6% matched improvement, weaker than the median and an attention control. The worst miss occurs in Q4 2024; the interval and flags are imperfect. Longer blackouts degrade predictions significantly. The work also tests downstream revenue forecasting; added attention and reconstruction do not beat lagged revenue growth. Text analysis records disclosed reporting changes with traceable sources. The final deliverable includes an offline research replay, SQLite, tests, reproducible notebooks and papers. The next step is audited historical vintages, more firms and prospective evaluation, not a claim of alpha.

## Five-minute presentation outline
0:00 why missing operating data matters; 0:45 exact observation and availability problem; 1:30 dataset and cutoff; 2:20 baselines and measured comparison; 3:10 Q4 failure, intervals and SignalDecay; 4:00 revenue / forensic findings; 4:35 replay and next research. Show the comparison graph and the failure quarter, not just the architecture.

## Technical interview defense
- Why Wikipedia? Public, dated, aggregate and reproducible. It measures attention, not adoption. Control signals expose confounding.
- Why Netflix? Documented discontinuation and a long historical disclosed KPI series; selection is a case study, not a random sample.
- Why ridge? Tiny quarterly sample, interpretable regularization and matched feature comparisons. High-capacity models would be difficult to validate.
- Why no random split? It leaks future regimes; chronological evaluation preserves information ordering.
- What is the difference between 4.44M and 4.61M? A modest matched-model MAE difference, not statistical evidence of broad superiority.
- How did you prevent leakage? Freeze label and financial eligibility at the anchor, gate proxies by the forecast cutoff, refit scaling on training data, and reveal only after forecasting.
- Is it genuinely point-in-time? Corporate dates are original, but proxy historical vintages are unverified. It is availability-constrained retrospective research.
- What did the control show? Related/broad attention ridge performed better. Signal specificity is not established.
- What about 2025Q1? A prediction without a regularly disclosed actual; no scored accuracy.
- Why interval miscalibration? Small, dependent, shifting residuals; historical quantiles are not guarantees.
- What is the business recommendation? Use proxies as hypothesis-generating inputs, not replacements for disclosure. No investment return claims.
- How would you improve? Multiple businesses, licensed as-of vintages, richer signals, externally validated prospective evaluation, robust uncertainty.
- What is the limitation of forensics? Manual in-sample, selected candidates, no independent full corpus evaluation.
- Is there real-time production deployment? No; local/offline and API code, no verified remote deployment.

## Behavioral examples (adapt truthfully)
Challenge: An initially attractive matched improvement was not robust. Situation: the target KPI disappeared. Task: isolate incremental information under reporting gaps. Action: compare simpler controls, review chronological errors and retain an adverse quarter. Result: clear evidence of proxy limitations and a better research plan. Only describe as your own experience if you independently reproduced and understood these steps.
