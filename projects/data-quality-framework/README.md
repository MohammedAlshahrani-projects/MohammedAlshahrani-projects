# Data Quality Framework

Run configurable completeness, uniqueness and domain checks.

**Stack:** Python · Governance · Testing

## Quick start

Python 3.10+; no third-party dependencies.

```bash
python main.py
python -m unittest discover -s tests -v
```

## Architecture

```mermaid
flowchart LR
 A[Customer CSV] --> C[Rule engine]
 B[JSON rules] --> C
 C --> D[Quality report]
```

## Implementation notes

Rules are configured in data/rules.json. Output includes row numbers, pass rates and statuses. Uniqueness flags every duplicate occurrence.

See `main.py`, `data/` and `tests/`. Generated artifacts are written to `output/`.

## Scope

Independent educational demonstration using fictional data. No production connections, client data or employer intellectual property. Real deployment requires additional validation, security and monitoring.
