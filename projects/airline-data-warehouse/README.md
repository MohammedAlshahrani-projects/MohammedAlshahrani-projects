# Airline Data Warehouse

Build a reproducible star schema from synthetic airline bookings.

**Stack:** SQL · Python · SQLite

## Quick start

Python 3.10+; no third-party dependencies.

```bash
python main.py
python -m unittest discover -s tests -v
```

## Architecture

```mermaid
flowchart LR
 A[Booking CSV] --> B[Validate and normalize]
 B --> C[Dimensions and fact]
 C --> D[Route revenue CSV]
```

## Implementation notes

One booking per fact. Date, route and channel dimensions; integer halalas for revenue. Upsert by booking ID ensures repeatable loads. SQLite reference model, not deployed Synapse SQL.

See `main.py`, `data/` and `tests/`. Generated artifacts are written to `output/`.

## Scope

Independent educational demonstration using fictional data. No production connections, client data or employer intellectual property. Real deployment requires additional validation, security and monitoring.
