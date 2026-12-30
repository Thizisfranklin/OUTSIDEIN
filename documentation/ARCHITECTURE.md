# OutsideIn architecture atlas

Twenty diagrams of implemented data and research paths. Arrows indicate data/control dependency, not causal effects. The CI/deployment design is provided but its remote execution is unverified. Mermaid renders on GitHub; all diagrams are editable text.

## 1. System context
```mermaid
flowchart LR
 SEC[SEC original filings] --> P[Python data pipeline]
 Wiki[Wikimedia monthly views] --> P
 P --> R[Experiments]
 R --> DB[(SQLite)]
 DB --> API[FastAPI]
 R --> Web[Offline replay]
 R --> Pub[Research publications]
```
## 2. Research question
```mermaid
flowchart LR
 A[Last disclosed KPI] --> B[Simulated reporting gap]
 C[Observable attention] --> D[Estimate]
 B --> D
 D --> E[Historical actual revealed]
 E --> F[Error and reliability]
```
## 3. SEC acquisition
```mermaid
flowchart TD
 A[Submissions history] --> B[8-K candidates]
 B --> C[Exhibit 99.1]
 C --> D[File hash and acceptance date]
 D --> E[Source registry]
 D --> F[Quarterly extraction]
```
## 4. Alternative data
```mermaid
flowchart LR
 A[Four article titles] --> B[Monthly pageview API]
 B --> C[Raw JSON]
 C --> D[Month and views]
 D --> E[Assumed availability date]
 E --> F[Features]
```
## 5. Data layers
```mermaid
flowchart TD
 A[Raw public inputs] --> B[Source registry and hashes]
 A --> C[Processed corporate and pageviews]
 C --> D[As-of features]
 D --> E[Forecasts and metrics]
 E --> F[SQLite and HTML]
 E --> G[Figures and reports]
```
## 6. Publication cutoff
```mermaid
flowchart LR
 A[Anchor filing] --> B[Hidden quarters]
 B --> C[Quarter end plus 10 days]
 C --> D[Original target filing]
 X[Proxy publication assumption] --> C
```
Only proxy records available by C enter the feature set; target D is excluded until reveal.
## 7. BlindSpot feature gate
```mermaid
flowchart TD
 A[Candidate features] --> B{Available by cutoff?}
 B -->|Yes| C[Anchor and proxy features]
 B -->|No| D[Exclude]
 C --> E[Match feature-complete models]
```
## 8. Training
```mermaid
flowchart LR
 A[Historical labeled examples] --> B[Eligibility by anchor disclosure]
 B --> C[Fit scaler]
 C --> D[Fit ridge alpha 10]
 D --> E[Predict cumulative change]
 E --> F[Add anchor KPI]
```
## 9. Benchmarks
```mermaid
flowchart TD
 A[Common origins] --> B[Persistence]
 A --> C[Median and seasonal]
 A --> D[History ridge]
 A --> E[Alternative ridge]
 A --> F[Attention control]
 B & C & D & E & F --> G[Matched errors]
```
## 10. Blackout scenarios
```mermaid
flowchart LR
 T[Target quarter] --> H1[1 quarter hidden]
 T --> H2[2 quarters hidden]
 T --> H4[4 quarters hidden]
 H1 & H2 & H4 --> X[Same target different anchor]
```
## 11. Evaluation
```mermaid
flowchart LR
 D[Development through 2022] --> F[Final eight quarters]
 F --> E[Absolute error]
 E --> M[MAE RMSE bias]
 E --> B[Paired block bootstrap]
 F --> O[2025Q1 unscored]
```
## 12. GrowthDNA
```mermaid
flowchart LR
 F[Financial history] --> R[Next-quarter revenue growth]
 A[Attention changes] --> R
 K[Reconstructed membership change] --> R
 R --> C[Compare to lagged growth]
```
## 13. MetricForensics
```mermaid
flowchart TD
 A[Original letters] --> B[Keyword candidates]
 B --> C[Review labels]
 B --> D[Scoped reporting rule]
 C & D --> E[Candidate-level precision and recall]
 E --> F[Event registry]
```
## 14. SignalDecay residual bands
```mermaid
flowchart LR
 A[Previously revealed residuals] --> B[Absolute errors]
 B --> C{At least five?}
 C -->|Yes| D[Empirical 80th percentile radius]
 C -->|No| E[No interval]
 D --> F[Prediction plus or minus radius]
```
## 15. Monitoring
```mermaid
flowchart LR
 A[Training attention range] --> D[Range flag]
 B[Previous revealed errors] --> E[Error doubling flag]
 C[New prediction & interval] --> F[Review evidence]
 D & E --> F
```
## 16. SQL relationships
```mermaid
erDiagram
 CORPORATE ||--o{ FEATURES : quarter
 FEATURES ||--o{ FORECASTS : scenario
 FORECASTS }o--|| METRICS : aggregate
 CORPORATE ||--o{ FORENSICS : quarter
```
Conceptual keys (tables are materialized CSV snapshots, not enforced foreign keys).
## 17. Replay
```mermaid
stateDiagram-v2
 [*] --> Select
 Select --> Estimate
 Estimate --> Reveal: actual exists
 Estimate --> Unverified: no actual
 Reveal --> Select: change selection
 Unverified --> Select
```
## 18. API boundary
```mermaid
flowchart LR
 A[Client scenario parameters] --> B[FastAPI validation]
 B --> C[(Read-only SQLite query)]
 C --> D{Reveal requested?}
 D -->|No| E[Remove target outcome fields]
 D -->|Yes| F[Return eligible outcome]
```
## 19. Reproducibility and QA
```mermaid
flowchart LR
 A[Frozen CSVs] --> B[Model rerun]
 B --> T[Unit tests]
 B --> S[Store and figure rebuild]
 S --> P[PDF production]
 S --> U[Mock-DOM replay test]
```
## 20. Proposed deployment verification
```mermaid
flowchart TD
 A[GitHub branch] --> B[CI workflow]
 B --> C[Python dependencies]
 C --> D[Model and tests]
 D --> E[Docker image build]
 E --> F[Future hosting and browser smoke test]
```
Remote workflow and hosting were not verified during the research build.
