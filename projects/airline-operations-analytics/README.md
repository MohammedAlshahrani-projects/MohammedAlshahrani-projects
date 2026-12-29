# 04 / Airline Operations Analytics

**Python · KPIs · JSON** · Independent portfolio project · Synthetic data

[← Portfolio index](../../README.md) · [Website](https://mohammedalshahrani-projects.github.io/MohammedAlshahrani-projects/)

## Executive summary

**Business problem:** Operational teams need clear metric definitions for punctuality, cancellation and seat utilization.

**Solution:** Aggregate by route with distinct operated-flight and scheduled-flight denominators.

**Demonstration:** 3 operated flights out of 4 scheduled; overall demo load factor 88.89%.

## Architecture

```mermaid
flowchart LR
 A["Flight CSV"] -->  B["Route grouping"] -->  C["KPI calculation"] -->  D["JSON"]
```

## Reproduce the demo

From this project directory, with Python 3.10 or later:

```bash
python main.py
python -m unittest discover -s tests -v
```

No external service or credentials are required. Generated files are ignored by Git.

## Expected sample output

| Route | Scheduled | OTP | Load factor |
|---|---:|---:|---:|
| JED–RUH | 3 | 100% | 91.67% |
| RUH–DMM | 1 | 0% | 83.33% |

These are expected results derived from the bundled fixture, not production statistics or measured business improvements.

**Output:** `output/route_metrics.json`

## Repository map

- [main.py](main.py): core implementation and command-line entry point.
- [data/](data/): synthetic inputs.
- [tests/](tests/): reproducible unit tests.

## Quality and validation

Route KPI calculations, empty input and capacity checks in the implementation.

## Production roadmap

Support timezone-aware flight timestamps, real operational dimensions and a BI semantic model.

## Scope and limitations

This is an educational reference implementation, not a production deployment. It contains no proprietary employer code, real passenger or customer data, or live credentials. The sample is intentionally small and does not establish production-scale performance.
