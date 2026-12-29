# Vendor Reporting Automation

Match vendor transactions to a warehouse extract and flag exceptions.

**Stack:** Python · Decimal · CSV

## Quick start

Python 3.10+; no third-party dependencies.

```bash
python main.py
python -m unittest discover -s tests -v
```

## Architecture

```mermaid
flowchart LR
 A[Vendor CSV] --> C[Reconcile keys and amounts]
 B[Warehouse CSV] --> C
 C --> D[Exception CSV and summary]
```

## Implementation notes

Statuses distinguish matches, amount differences, duplicates and records missing on either side. Email and production DWH integration are outside this demo.

See `main.py`, `data/` and `tests/`. Generated artifacts are written to `output/`.

## Scope

Independent educational demonstration using fictional data. No production connections, client data or employer intellectual property. Real deployment requires additional validation, security and monitoring.
