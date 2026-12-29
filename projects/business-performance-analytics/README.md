# Business Performance Analytics

**Python · KPIs · JavaScript** · Cross-industry reference implementation

[← Portfolio](../../README.md) · [Website](https://mohammedalshahrani-projects.github.io/MohammedAlshahrani-projects/)

## Business problem

Management needs consistent revenue and order-status metrics across sales channels.

## Solution

Analyze revenue, order completion, cancellation and channel-level performance from transactional data.

## Architecture

```mermaid
flowchart LR
A["Order CSV"] --> B["Validate"] --> C["Aggregate by channel"] --> D["KPI JSON"] --> E["Portfolio dashboard"]
```

## Run locally

Python 3.10+, no external dependencies. From this folder:

```bash
python main.py
python -m unittest discover -s tests -v
```

## Expected fixture output

| Channel | Orders | Completed revenue (SAR) | Completion | Cancellation |
|---|---:|---:|---:|---:|
| All | 6 | 3,300 | 66.67% | 16.67% |
| Online | 3 | 1,900 | 66.67% | 33.33% |
| Store | 3 | 1,400 | 66.67% | 0% |

Output: `output/performance.json`. Figures are synthetic examples, not actual business results.

## Code and data

[Implementation](main.py) · [Synthetic data](data/) · [Unit tests](tests/)

## Scope and limitations

Small static fixture. Dashboard uses the same synthetic rows embedded in JavaScript; it is not live-connected to Python. Revenue includes completed orders only; status rates use all orders.
