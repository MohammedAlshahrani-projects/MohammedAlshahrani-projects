# Government-style Data Intake & Audit

**Python · Data integration · Data quality · Audit reporting**

## Context

Inspired by professional experience collecting, validating and consolidating data from government and private entities, using Informatica Developer and SFS/Kiteworks workflows. This independent demonstration is not affiliated with LCGPA and does not reproduce its actual implementation, data, systems or policies.

## Reference architecture

```mermaid
flowchart LR
A["Authorized file exchange (conceptual)"] --> B["Local CSV landing"]
B --> C["Schema and quality validation"]
C --> D["Accepted records + source lineage"]
C --> E["Rejected records + reasons"]
D --> F["Warehouse-ready CSV"]
E --> G["Audit summary"]
D --> G
```

The demo starts at a local landing directory, not a real SFS/Kiteworks server. In an enterprise design, Informatica or Azure Data Factory could orchestrate ingestion; authentication, encryption, access controls, retention and approval workflows must be configured separately.

## Run locally

Python 3.10+, standard library only.

```bash
python main.py
python -m unittest discover -s tests -v
```

## Expected fixture results

| Metric | Count |
|---|---:|
| Files processed | 2 |
| Records received | 5 |
| Accepted | 3 |
| Rejected | 2 |

The fixtures use invented entity codes and submission amounts. One duplicate key and one missing required value are deliberately included. Accepted records carry file and row lineage; rejected records carry source and reason. The audit file reports counts by file.

## Outputs

- `output/accepted.csv` — validated warehouse-ready rows with lineage.
- `output/rejected.csv` — rejected row identifiers and reasons.
- `output/audit.json` — file-level counts.

## Production considerations

Add a formal data contract, file integrity verification, controlled access, secure transport, persistent load tracking, monitoring, retry and quarantine policies. The local example does not claim compliance with any particular government standard or demonstrate a live Informatica/Kiteworks integration.
