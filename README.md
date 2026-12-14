# Advanced Log & Cost Analyzer

A Python command-line tool that analyzes application logs and cloud billing data. It counts errors and warnings, tracks team spending, identifies teams exceeding their budgets, and generates JSON and CSV reports.

## Features

- Parses application log files.
- Counts ERROR and WARNING messages for each service.
- Detects and skips malformed log entries.
- Calculates total costs and budgets for each team.
- Identifies teams that exceed their budgets.
- Displays results in formatted terminal tables.
- Generates JSON and CSV reports.

## Technologies Used

- Python
- CSV and JSON modules
- Tabulate
- Command-line arguments

## Project Structure

```text
log_cost_analyzer/
│
├── data/
│   ├── app.log
│   └── billing.csv
│
├── .venv/
├── .gitignore
├── main.py
├── parsers.py
├── report.py
├── requirements.txt
├── report.json
├── report.csv
└── README.md
```
## Installation and Usage

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install the required dependencies:

```bash
pip install -r requirements.txt
```
4. Run the program with the log file and billing file paths:

```bash
python main.py data/app.log data/billing.csv
```

The program displays the analysis in the terminal and generates `report.json` and `report.csv`.