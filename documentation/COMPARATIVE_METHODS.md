# Comparative research design

The unit is a company-specific issuer observation. The CSV files in `data/comparative` preserve the original source links, measurement unit and company-specific period or release date. Numeric snapshots were manually transcribed from public issuer filings and official results (one Roblox February release is an issuer press release syndicated via Business Wire). The Spotify, Duolingo and DoorDash panel uses the comparative tables as published in later earnings releases; this is retrospective and not certified point-in-time data. The first Meta case and Roblox monthly replay retain original release dates.

## BlindSpot: Meta

Freeze Facebook DAU at Q4 2022. Train only on Q4 2021–Q4 2022 (five observations). Compare three estimators for the four hidden 2023 quarters:
- persistence: 2,000 million;
- trend: use the 2021Q4–2022Q4 change divided by four, extrapolated from the anchor;
- ratio bridge: median pre-anchor Facebook DAU / Family DAP, multiplied by each target quarter's reported Family DAP.

The ratio bridge uses information available only at the **target release**, not before earnings. It is an issuer signal, distinct from Netflix's external Wikipedia proxy and modeled pre-release cutoff. Facebook DAU is based on the Facebook/Messenger population; Family DAP covers the broader family of apps. The ratio is not a demographic share because denominator and numerator are different measurement populations. Score all four estimates against historical Facebook DAUs; MAE in millions. No parameters update during the four-quarter blackout. Q1 2024 estimates use all nine preceding reported pairs and are **unscored**. No claim of calibrated uncertainty with four targets.

## SignalDecay and cadence: Roblox

At each January, February, and March 2023 disclosure, compute the midpoint of the issuer's estimated monthly bookings range. Estimate first-quarter bookings as three times the mean of all eligible monthly midpoints. Compare with the subsequently released quarterly booking number and compute calendar days until the quarter report. The Q4 2022 quarterly level is a naive benchmark, with acknowledged seasonality. This is one observed quarter with three nested information sets. Summed monthly ranges are not a statistical interval or necessarily equivalent to the final accounting measurement. Roblox announced it would end routine monthly publication after March 2023 but retain quarterly reporting; no fabricated monthly actuals follow.

## GrowthDNA: subscriber growth

For a company and matched period, let A be reported MAU and S paid subscriptions. The accounting identity is log(S1/S0) = log(A1/A0) + log((S1/A1)/(S0/A0)). Multiplying by 100 expresses log points. Compare Q4 2024 to Q4 2025 across two businesses; visualize both quarterly series rebased to Q1 2024. Duolingo also has a contemporaneous DAU/MAU engagement ratio. Spotify publishes quarter-end audience and premium users, Duolingo averages monthly activity over the quarter and reports paid accounts at period end. These crude ratios are neither official conversion rates nor cohort probabilities. Currency comparisons use dimensionless ratios only.

## GrowthDNA: marketplace

For DoorDash R = Orders × (Marketplace GOV / Orders) × (Revenue / Marketplace GOV). Summing the three log differences gives reported revenue log growth. Analyze quarter-end Q4 2024 to Q4 2025 with a nine-quarter series. GOV/order is an accounting proxy (unlike an actual per-order observed basket average). Deliveroo entered the consolidated reporting perimeter in Q4 2025; the results are reported business growth, not isolated organic growth or causal driver effects.

## MetricForensics: Airbnb

Compare 2024's booked-unit figure as reported in the 2024 and 2025 10-Ks. The earlier definition counted nights and seats for experiences. The later explicitly includes seats for services as well. Both published annual values round to 492M, but no exact numerical impact can be established. Gross Booking Value is comparable in the overlapping records at published precision. Retain separate vintages; do not silently overwrite. The disclosure registry also records Meta, Netflix, Roblox and DoorDash events.

## Integration and limits

Netflix remains the independently reproduced alternative-data modeling case. The comparative work expands measurement regimes and tests transparent baseline pipelines, rather than asserting external digital signals were acquired for every company. Reproduce with `python -m src.comparative`. All charts and numeric outputs derive from the CSV files. No sample-size or multiple-testing claims are made; no cross-company pooled model, proprietary data or trading backtest. Additional longitudinal proxy acquisition and genuinely prospective testing remain research extensions.
