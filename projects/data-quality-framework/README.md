# 05 / Data Quality Framework

**Python · JSON rules · Governance** · Independent portfolio project · Synthetic data

[← Portfolio index](../../README.md) · [Website](https://mohammedalshahrani-projects.github.io/MohammedAlshahrani-projects/)

## Executive summary

**Business problem:** Recurring completeness and consistency issues need transparent, repeatable checks rather than manual inspection.

**Solution:** A configurable rules engine for required values, uniqueness and allowed domains, with row-level failure evidence.

**Demonstration:** One passing rule and three failing rules in a deliberately imperfect three-row fixture.

## Architecture

```mermaid
flowchart LR
 A["CSV + rule config"] -->  B["Rule engine"] -->  C["Failure evidence"] -->  D["Quality report"]
```

## Reproduce the demo

From this project directory, with Python 3.10 or later:

```bash
python main.py
python -m unittest discover -s tests -v
```

No external service or credentials are required. Generated files are ignored by Git.

## Expected sample output

| Rule | Pass rate |
|---|---:|
| customer_id required | 100% |
| customer_id unique | 33.33% |
| country required | 66.67% |
| channel allowed | 66.67% |

These are expected results derived from the bundled fixture, not production statistics or measured business improvements.

**Output:** `output/quality_report.json`

## Repository map

- [main.py](main.py): core implementation and command-line entry point.
- [data/](data/): synthetic inputs.
- [tests/](tests/): reproducible unit tests.

## Quality and validation

Expected failing row numbers and empty-input behavior.

## Production roadmap

Add dataset contracts, rule severity, threshold gates and a persistent quality history.

## Scope and limitations

This is an educational reference implementation, not a production deployment. It contains no proprietary employer code, real passenger or customer data, or live credentials. The sample is intentionally small and does not establish production-scale performance.
