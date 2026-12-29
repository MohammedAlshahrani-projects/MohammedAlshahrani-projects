# 02 / Aviation Reporting Pipeline

**Python · ETL · JSON** · Independent portfolio project · Synthetic data

[← Portfolio index](../../README.md) · [Website](https://mohammedalshahrani-projects.github.io/MohammedAlshahrani-projects/)

## Executive summary

**Business problem:** Daily reporting requires consistent date scope, valid flight states and visibility into rejected records.

**Solution:** Filter flight events by date, validate capacity and status, deduplicate flight IDs and export an API-ready JSON file.

**Demonstration:** 3 accepted flights and 0 rejected in the default fixture; duplicate inputs exercise the rejection path.

## Architecture

```mermaid
flowchart LR
 A["Flight CSV"] -->  B["Date scope"] -->  C["Validation"] -->  D["JSON + rejects"]
```

## Reproduce the demo

From this project directory, with Python 3.10 or later:

```bash
python main.py
python -m unittest discover -s tests -v
```

No external service or credentials are required. Generated files are ignored by Git.

## Expected sample output

| Default reporting date | Accepted | Rejected |
|---|---:|---:|
| 2026-01-01 | 3 | 0 |

These are expected results derived from the bundled fixture, not production statistics or measured business improvements.

**Output:** `output/daily_report.json`

## Repository map

- [main.py](main.py): core implementation and command-line entry point.
- [data/](data/): synthetic inputs.
- [tests/](tests/): reproducible unit tests.

## Quality and validation

Reporting-date scope and duplicate rejection.

## Production roadmap

Add contract schemas, secure transport, retries, audit logging and alerts.

## Scope and limitations

This is an educational reference implementation, not a production deployment. It contains no proprietary employer code, real passenger or customer data, or live credentials. The sample is intentionally small and does not establish production-scale performance.
