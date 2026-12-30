# Architecture

## Research data lineage

```mermaid
flowchart LR
    SEC[Original SEC filings] --> E[Corporate extraction]
    W[Wikimedia monthly article counts] --> P[Proxy preparation]
    E --> D[(Dated corporate and attention snapshots)]
    P --> D
    D --> A[Availability-constrained features]
    A --> M[Historical blackout experiments]
    M --> F[Forecasts and evaluation]
    F --> DB[(SQLite)]
    F --> R[Research paper and figures]
    DB --> API[FastAPI]
    F --> HTML[Offline Research Replay]
```

Corporate data are dated by original disclosure. Proxy availability is assumed and stress-tested, not certified against historical vendor vintages. Source URLs, byte hashes, and timestamps are recorded in the data registry. Full issuer HTML is reacquired rather than redistributed.

## Experimental boundary

```mermaid
flowchart LR
    A[Last allowed KPI disclosure] --> B[Withhold intervening outcomes]
    B --> C[Forecast cutoff]
    P[Proxy observations available by cutoff] --> C
    C --> D[Train on eligible previous labels]
    D --> E[Forecast and empirical residual band]
    E --> F[Reveal later disclosed actual]
    F --> G[Matched evaluation]
```

Source preparation is separated from training. All scaling is fitted within each eligible training slice. Final evaluation uses common target quarters across the main models; the 2025Q1 estimate is unscored.

## Serving

The source tables and experiment results are materialized in SQLite for local API queries and in a client-side artifact for an offline replay. The latter contains actual outcomes in its bundled payload and is not a secure blind-test service. The Python API separates estimates from optional reveal results for ordinary client requests. The Dockerfile and workflow support reproduction; hosting and remote execution are separate from model validation.

## Comparative extension

Issuer snapshots in data/comparative are kept separate by company and vintage. src.comparative.py computes Meta disclosure bridges, Roblox cadence replay, subscription and marketplace log decompositions, and Airbnb definition overlap. Its JSON and figures feed the public overview and comparison replay. The existing Netflix SQLite/API path is preserved.
