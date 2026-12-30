# Stage-one review and remaining research
| Reviewer lens | What passes | Remaining concern / decision |
|---|---|---|
| Research scientist | Measured matched comparison, frozen final period | One case, eight final quarters, selected after seeing disclosure history |
| Quant researcher | Controls, chronological anchors, bootstrap sensitivity | No audited proxy vintages, no market-return backtest; block interval exploratory |
| Product scientist | Product-to-monetization test and adverse finding | Attention not adoption; no causal inference or user-level signal |
| Data engineer | Source registry, hashes, extraction, durable snapshots, SQLite | Network acquisition requires user contact and public endpoint availability |
| ML engineer | Modular code, unit tests, reproducible figures, mock-DOM logic | Visual browser smoke test blocked; hosted deployment not verified |
| Hiring reviewer | Source-linked case, editable deck, clear negative finding | Candidate must independently learn, reproduce and defend work |

## Release criteria and scope
- Data: 37 quarter records, 36 disclosed membership outcomes, 468 views rows; numeric snapshot and original source links/byte hashes included. Full issuer HTML not redistributed.
- BlindSpot: matched comparison with historical/control/naive baselines; one-, two-, four-quarter gaps, fixed alpha.
- GrowthDNA: next-quarter revenue-growth study, negative result.
- MetricForensics: 11 reviewed candidate events, six positive; candidate-selected in-sample rule only.
- SignalDecay: assumed proxy lag plus residual bands and flags; warning misses disclosed.
- Replay: local offline artifact, API, SQL examples, logic test. Actual browser QA blocked by missing Chromium, not claimed as passed.
- Publications: editable PPTX (13 slides), a technical paper (10 pages), memo (3 pages), SVG/PNG figures. Real data/units and source references retained.
- Engineering: nine Python unit tests and separate JS test, CI/Docker scaffolding. Remote CI and live deployment not yet verified.
- Education: notebooks, twenty editable architecture diagrams, beginner/technical study guide and role-based career material.

## Next stage
Pre-register another company and prospective period before collecting additional outcomes. Acquire audited as-of data from licensed or public sources, add meaningful controls, test alternative proxy families and interval stability, validate extraction against an independent reviewer, and measure downstream value beyond lagged financials. Do not trade on the current model; no return evidence.
