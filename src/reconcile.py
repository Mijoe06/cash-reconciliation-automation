"""
Cash Reconciliation Automation

Matches POS / cash records against electronic settlement reports
and flags discrepancies.

Status: work in progress. Functions marked TODO still need to be built.
"""

from pathlib import Path

import pandas as pd

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
OUTPUT_DIR = Path(__file__).resolve().parent.parent / "output"


def load_data():
    """Load the POS transactions and the settlement report."""
    pos = pd.read_csv(DATA_DIR / "sample_pos_transactions.csv")
    settlement = pd.read_csv(DATA_DIR / "sample_settlement_report.csv")
    return pos, settlement


def clean_data(pos, settlement):
    """Standardize dates, amounts and IDs in both tables."""
    # TODO: convert date columns with pd.to_datetime
    # TODO: round amounts to 2 decimals
    # TODO: strip spaces / uppercase transaction IDs
    return pos, settlement


def reconcile(pos, settlement):
    """Match the two sources and label each transaction.

    Expected labels:
      - "Matched"              same ID and same amount
      - "Amount difference"    same ID, different amount
      - "Missing from settlement"  card payment in POS but not settled
      - "Missing from POS"     settled but never recorded at POS
      - "Cash (not settled)"   cash payments, expected to be absent
    """
    # TODO: merge on transaction_id with how="outer" and indicator=True
    # TODO: assign a status label to each row
    raise NotImplementedError("Reconciliation logic not built yet")


def export_report(results):
    """Write the reconciliation results to an Excel file."""
    # TODO: create OUTPUT_DIR and save results to reconciliation_report.xlsx
    raise NotImplementedError("Export not built yet")


def main():
    pos, settlement = load_data()
    pos, settlement = clean_data(pos, settlement)
    print(f"Loaded {len(pos)} POS records and {len(settlement)} settlement records")
    # results = reconcile(pos, settlement)
    # export_report(results)


if __name__ == "__main__":
    main()
