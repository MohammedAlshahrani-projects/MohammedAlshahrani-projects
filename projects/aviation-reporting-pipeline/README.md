# Aviation Reporting Pipeline

Validate flight events and export a daily API-ready reporting payload.

**Stack:** Python · ETL · JSON

## Quick start

Python 3.10+; no third-party dependencies.

```bash
python main.py
python -m unittest discover -s tests -v
```

## Architecture

```mermaid
flowchart LR
 A[Flight events] --> B[Date filter]
 B --> C[Validate and deduplicate]
 C --> D[JSON payload]
```

## Implementation notes

Use `python main.py --date 2026-01-02` to select a reporting date. Accepted and rejected records are exported; no live API call.

See `main.py`, `data/` and `tests/`. Generated artifacts are written to `output/`.

## Scope

Independent educational demonstration using fictional data. No production connections, client data or employer intellectual property. Real deployment requires additional validation, security and monitoring.
