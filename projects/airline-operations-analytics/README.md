# Airline Operations Analytics

Calculate route-level punctuality, cancellation and load-factor metrics.

**Stack:** Python · Analytics · KPIs

## Quick start

Python 3.10+; no third-party dependencies.

```bash
python main.py
python -m unittest discover -s tests -v
```

## Architecture

```mermaid
flowchart LR
 A[Flight CSV] --> B[Group by route]
 B --> C[Compute KPIs]
 C --> D[JSON report]
```

## Implementation notes

OTP is operated departures less than 15 minutes late. Cancellation rate uses scheduled flights. Load factor uses operated-flight passengers divided by operated-flight seats.

See `main.py`, `data/` and `tests/`. Generated artifacts are written to `output/`.

## Scope

Independent educational demonstration using fictional data. No production connections, client data or employer intellectual property. Real deployment requires additional validation, security and monitoring.
