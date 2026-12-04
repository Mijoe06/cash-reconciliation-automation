# Cash Reconciliation Automation 🧾

> 🚧 **Status: In progress.** This repository is being built step by step.

A Python tool that automates daily cash reconciliation: it matches point-of-sale (POS) and cash records against electronic settlement reports, then flags any discrepancies for review.

This project comes from real work. As a Residence Advisor, I reconcile daily cash flows and electronic settlement reports every night. This tool takes that manual process and turns it into a repeatable, auditable script.

## What it will do

- [ ] Load POS transaction records and settlement reports from CSV or Excel
- [ ] Clean and standardize dates, amounts and transaction IDs
- [ ] Match transactions between the two sources
- [ ] Flag unmatched items, amount differences and duplicates
- [ ] Export a reconciliation summary to Excel for management review

## Tools

- **Python** with **pandas** for data processing
- **openpyxl** for Excel output

## Project structure

~~~
cash-reconciliation-automation/
├── data/
│   ├── sample_pos_transactions.csv     # synthetic sample data
│   └── sample_settlement_report.csv    # synthetic sample data
├── src/
│   └── reconcile.py                    # reconciliation logic
├── requirements.txt
└── README.md
~~~

## How to run

~~~bash
python -m venv .venv
# Windows: .venv\Scripts\activate   |   macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python src/reconcile.py
~~~

## Data note

All data in this repository is **synthetic** (made up for demonstration). No real employer, customer or resident data is used.

## Author

**Micael Aoue**, BBA Accounting student at Laurentian University · [LinkedIn](https://www.linkedin.com/in/micael-aoue-bba-accounting-a471aa30a)
