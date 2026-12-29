# 01 / Airline Data Warehouse

**Python · SQL · SQLite** · Independent portfolio project · Synthetic data

[← Portfolio index](../../README.md) · [Website](https://mohammedalshahrani-projects.github.io/MohammedAlshahrani-projects/)

## Executive summary

**Business problem:** Booking data needs a consistent reporting grain and reusable dimensions before it can support reliable revenue analysis.

**Solution:** A relational star schema with route, channel and date dimensions; booking-level facts; validated, repeatable upserts.

**Demonstration:** SAR 1,630 across 6 passengers in the bundled three-booking fixture.

## Architecture

```mermaid
flowchart LR
 A["Booking CSV"] -->  B["Validation"] -->  C["Star schema"] -->  D["Revenue mart"]
```

## Reproduce the demo

From this project directory, with Python 3.10 or later:

```bash
python main.py
python -m unittest discover -s tests -v
```

No external service or credentials are required. Generated files are ignored by Git.

## Expected sample output

| Route | Passengers | Revenue (SAR) |
|---|---:|---:|
| JED–RUH | 3 | 880 |
| RUH–DMM | 3 | 750 |

These are expected results derived from the bundled fixture, not production statistics or measured business improvements.

**Output:** `output/route_revenue.csv`

## Repository map

- [main.py](main.py): core implementation and command-line entry point.
- [data/](data/): synthetic inputs.
- [tests/](tests/): reproducible unit tests.
- [schema.sql](schema.sql): dimensional schema.

## Quality and validation

Idempotent loads; duplicate booking rejection; foreign-key and monetary constraints.

## Production roadmap

Port to an analytical warehouse, add incremental ingestion, orchestration and monitoring.

## Scope and limitations

This is an educational reference implementation, not a production deployment. It contains no proprietary employer code, real passenger or customer data, or live credentials. The sample is intentionally small and does not establish production-scale performance.
