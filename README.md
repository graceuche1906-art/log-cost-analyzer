# Log & Cost Analyzer

A Python command-line project that parses application logs and billing CSV data.
It counts ERROR and WARNING events by service, totals spending and budgets by
team, flags teams over budget, skips malformed log lines, and finds the busiest
minute in the log.

## Requirements
- Python 3.10 or newer
- Dependencies listed in `requirements.txt` (`tabulate`)

## Setup
Create and activate a virtual environment:

```bash
python3 -m venv .venv
# macOS/Linux:
source .venv/bin/activate
# Windows PowerShell:
.venv\\Scripts\\Activate.ps1
```

Install the dependency:

```bash
python -m pip install -r requirements.txt
```

## Run
From this project folder:

```bash
python3 main.py app.log billing.csv
```

The program prints two tables and creates `report.json` and `report.csv`.
The `.venv` folder is excluded from Git by `.gitignore`.
