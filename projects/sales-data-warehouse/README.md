# Sales Data Warehouse

**Python · SQL · SQLite** · Cross-industry reference implementation

[← Portfolio](../../README.md) · [Website](https://mohammedalshahrani-projects.github.io/MohammedAlshahrani-projects/)

## Business problem

Retail teams need a stable transaction grain and consistent dimensions for revenue reporting.

## Solution

Model retail transactions into a dimensional warehouse with reusable date, product and channel dimensions.

## Architecture

```mermaid
flowchart LR
A["CSV"] --> B["Validate"] --> C["Date / product / channel dimensions"] --> D["Order fact"] --> E["Revenue mart"]
```

## Run locally

Python 3.10+, no external dependencies. From this folder:

```bash
python main.py
python -m unittest discover -s tests -v
```

## Expected fixture output

| Channel | Completed orders | Revenue (SAR) |
|---|---:|---:|
| Online | 2 | 1,900 |
| Store | 2 | 1,400 |

Output: `output/channel_sales.csv`. Figures are synthetic examples, not actual business results.

## Code and data

[Implementation](main.py) · [Synthetic data](data/) · [Unit tests](tests/)

## Scope and limitations

SQLite reference model, not a deployed cloud warehouse. The sample treats completed orders as revenue; tax, returns and recognition policies are out of scope. Production requires incremental ingestion and monitoring.
