# Research and engineering decision log

| Sequence | Decision | Reason / alternative |
|---|---|---|
| 1 | Prioritize Netflix. | Documented cessation and adequate quarterly history. Other company cases not falsely represented as validated. |
| 2 | Use EDGAR initial earnings letters rather than secondary subscriber tables. | Preserves date and reported values. 39 exhibits collected, two non-quarter releases excluded. |
| 3 | Use Wikimedia monthly article-level counts. | Access verified; CC0. Google Trends/query normalization, app panels/paid feeds and Nielsen were considered but not acquired for formal model. |
| 4 | Keep 2016 membership records but blank consolidated revenue. | Summary first revenue row represented streaming only in those periods; avoid mixing measures. |
| 5 | Fixed cutoff quarter end +10, proxy release +7 assumption, sensitivity +30. | Avoid using target release and expose vintage limitations. |
| 6 | h=1/2/4 cumulative growth; freeze label and financial anchor. | Distinguishes current-quarter estimate from long disclosure blackout, avoids intervening-label leakage. |
| 7 | Fixed alpha=10 ridge and matched baselines. | Small sample discourages deep networks, boosting, high-dimensional feature searches; no holdout tuning. |
| 8 | Eight final quarters, prequential. | Test sequentially with only labels prior to anchor. No claim of a frozen model or preregistration beyond local protocol authored before scoring. |
| 9 | Empirical prior-error bands. | Few data points and serial dependence. Avoid claiming exact conformal coverage; report observed coverage and abstention heuristics. |
| 10 | Comparator articles and lag sensitivity. | Probe specificity and timing fragility. Spotify related comparator, Wikipedia general attention. |
| 11 | Add individual signal ablations after primary scoring for UI. | Exploratory only; fixed alpha, no model selection performed based on final results. |
| 12 | Next-quarter revenue target, no returns test. | Incremental economic relevance can be studied without false equivalence to trading profitability. |
| 13 | Rule-based MetricForensics. | 11 reviewed candidates too few for training/testing transformers. Scope rules adjusted on same candidate set, not a general accuracy claim. |
| 14 | Python, pandas, lxml, sklearn, SQLite, static HTML, FastAPI. | Small data; avoid unneeded Spark, cloud, warehouse, orchestration and paid LLM. SEC fetch uses thread pool with shared pacing. |
| 15 | Exclude full raw issuer text from archive. | Keep numeric snapshot, metadata, hashes and source acquisition script instead; Wikimedia CC0 raw data included. |
| 16 | Test hidden-label perturbation, dates and API reveal. | Most consequential risk is leakage. Initial test assumed all early months have YoY comparison; failed because 2015 source floor, corrected test to allow early partial/missing observation while enforcing full matched months from 2017. |
| 17 | Preserve surprising null results. | Alt-ridge modestly beats matched history but median/control are better at h=1; 4q reconstruction weak; revenue forecast negative. |
| 18 | Local PPTX and PDFs. | Requested downloadable archive. Reproducible Python publication and editable PowerPoint with embedded data/speaker notes; no cloud deployment or GitHub publication without authorization. |
 
## Open risks and next steps
Historical exact proxy vintages not available. Pageviews can be revised or imprecisely attributed. Researcher selected Netflix ex post; results not representative of all firms. Small final sample makes inference weak. Forecast bands poorly calibrated at h1 and wide at h4. Q4 2024 missed both monitoring flags. No post-discontinuation regular actual. No independent reviewer or out-of-sample NLP labels. Second-company modeling, external deployment and return evaluation not performed. Future work should use prospective source capture and blind annotation before adding model complexity.
