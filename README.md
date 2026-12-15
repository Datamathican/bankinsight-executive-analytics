# BankInsight | Executive Banking Analytics
AI-assisted educational case study of a fictional UK retail bank. No employer data or live deployment. 2,000 synthetic customers, 24 months, closed cohort with no new acquisition. Monetary amounts stored as integer pence. Contribution is revenue less operating cost and credit loss, not statutory profit.

## Reproduce
Python 3.11+; `pip install -r requirements.txt`, `python -m pytest -q`, `python run.py`. Outputs include SQLite database, CSV analytical marts and JSON metrics. Four local tests passed. Remote CI not yet verified.

## Architecture
```mermaid
flowchart LR
 A[Synthetic customer cohort] --> B[SQLite customer and monthly fact tables] --> C[SQL analytical marts] --> D[CSV for Tableau]
 C --> E[Executive recommendations]
 B --> F[Quality controls]
```

[Business requirements](docs/requirements.md) | [Executive report](docs/executive_report.md) | [Data dictionary and Tableau guide](docs/data.md) | [Interview guide](INTERVIEW_GUIDE.md)

The generator deliberately increases costs, losses and exit hazards in year two. Findings demonstrate analytical methods, not causal discovery or real bank performance.
