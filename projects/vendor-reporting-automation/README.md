# 03 / Vendor Reporting Automation

**Python · Decimal · CSV** · Independent portfolio project · Synthetic data

[← Portfolio index](../../README.md) · [Website](https://mohammedalshahrani-projects.github.io/MohammedAlshahrani-projects/)

## Executive summary

**Business problem:** Manual transaction reconciliation makes discrepancies and duplicate vendor submissions difficult to track.

**Solution:** Match transaction identifiers, compare exact decimal amounts and classify missing records, duplicates and mismatches.

**Demonstration:** 2 matched records and 4 exceptions across 6 reconciliation output rows.

## Architecture

```mermaid
flowchart LR
 A["Vendor + warehouse CSV"] -->  B["Key matching"] -->  C["Amount checks"] -->  D["Exception report"]
```

## Reproduce the demo

From this project directory, with Python 3.10 or later:

```bash
python main.py
python -m unittest discover -s tests -v
```

No external service or credentials are required. Generated files are ignored by Git.

## Expected sample output

| Status | Demo rows |
|---|---:|
| matched | 2 |
| amount_mismatch | 1 |
| duplicate | 1 |
| missing_in_warehouse | 1 |
| warehouse_only | 1 |

These are expected results derived from the bundled fixture, not production statistics or measured business improvements.

**Output:** `output/reconciliation.csv and output/summary.json`

## Repository map

- [main.py](main.py): core implementation and command-line entry point.
- [data/](data/): synthetic inputs.
- [tests/](tests/): reproducible unit tests.

## Quality and validation

All five reconciliation statuses; duplicate warehouse key rejection.

## Production roadmap

Add secure source connectors, scheduled execution, and authorized email delivery.

## Scope and limitations

This is an educational reference implementation, not a production deployment. It contains no proprietary employer code, real passenger or customer data, or live credentials. The sample is intentionally small and does not establish production-scale performance.
