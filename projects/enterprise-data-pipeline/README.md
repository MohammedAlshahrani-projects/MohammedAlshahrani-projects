# Enterprise Data Pipeline

**Python · ETL · JSON** · Cross-industry reference implementation

[← Portfolio](../../README.md) · [Website](https://mohammedalshahrani-projects.github.io/MohammedAlshahrani-projects/)

## Business problem

Business events from multiple source systems need repeatable validation and a traceable rejection path.

## Solution

Validate, deduplicate and transform business events into a daily JSON payload with exception records.

## Architecture

```mermaid
flowchart LR
A["CSV events"] --> B["Date scope"] --> C["Validate and deduplicate"] --> D["JSON + rejected events"]
```

## Run locally

Python 3.10+, no external dependencies. From this folder:

```bash
python main.py
python -m unittest discover -s tests -v
```

## Expected fixture output

| Date | Accepted | Rejected |
|---|---:|---:|
| 2026-01-01 | 3 | 1 |
| 2026-01-02 | 1 | 0 |

Output: `output/daily_events.json`. Figures are synthetic examples, not actual business results.

## Code and data

[Implementation](main.py) · [Synthetic data](data/) · [Unit tests](tests/)

## Scope and limitations

Local fixture only, no live API or source credentials. Production requires secure connectors, schema contracts, retries, monitoring and durable state.
