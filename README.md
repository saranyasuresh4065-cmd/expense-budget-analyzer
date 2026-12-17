# Automated Expense & Budget Analyzer (Python)

A lightweight Python script that reads daily expense records from a CSV file, calculates category-wise spending, checks against a monthly budget limit, and automatically generates a summary report (`summary_report.txt`).

## Tools & Concepts Used
- **Python:** `csv` module, dictionaries, conditional logic (`if/else`), and automated file I/O.

## Files Included
- `expenses.csv` — Sample daily expense dataset.
- `analyzer.py` — Main Python automation script.
- `summary_report.txt` — Auto-generated expense and budget status report.

## How to Run
```bash
python analyzer.py
# Automated Expense & Budget Analyzer (Python)

A Python project that reads daily expense records from a CSV file, calculates category-wise spending, checks against a monthly budget limit, generates a bar chart (`spending_chart.png`), detects the top spending category with a smart savings tip, and automatically saves a summary report (`summary_report.txt`).

## Tools & Concepts Used
- **Python:** `csv` module, dictionaries, conditional logic (`if/else`), automated file I/O, and `matplotlib` visualization.

## Files Included
- `expenses.csv` — Sample daily expense dataset.
- `analyzer.py` — Base expense & budget report generator.
- `smart_analyzer.py` — Upgraded script that creates `spending_chart.png` and appends a category savings tip to `summary_report.txt`.
- `spending_chart.png` — Category-wise spending bar chart.
- `summary_report.txt` — Auto-generated expense, budget status, and savings tip report.

## How to Run
```bash
python analyzer.py
python smart_analyzer.py

