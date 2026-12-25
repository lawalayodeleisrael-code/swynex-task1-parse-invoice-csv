"""
Parse invoice CSV - SWYNEX Task 01
Reads CSV with explicit types and logs malformed rows.
Usage: python parser.py
"""
import csv
import argparse
import logging
from datetime import datetime
from decimal import Decimal
from pathlib import Path

VALID_STATUSES = {"paid", "pending", "overdue"}

def parse_date(value, field, errors):
    try:
        return datetime.strptime(value.strip(), "%Y-%m-%d").date()
    except Exception:
        errors.append(f"{field} invalid date '{value}'")
        return None

def parse_amount(value, errors):
    try:
        amount = Decimal(str(value).strip())
        if amount <= 0:
            errors.append(f"amount must be > 0, got '{value}'")
            return None
        return amount
    except Exception:
        errors.append(f"amount invalid number '{value}'")
        return None

def parse_row(row):
    errors = []
    invoice_id = (row.get("invoice_id") or "").strip()
    if not invoice_id:
        errors.append("invoice_id missing")
    customer = (row.get("customer_name") or "").strip()
    if not customer:
        errors.append("customer_name missing")
    invoice_date = parse_date(row.get("invoice_date") or "", "invoice_date", errors)
    amount = parse_amount(row.get("amount") or "", errors)
    due_date = parse_date(row.get("due_date") or "", "due_date", errors)
    status = (row.get("status") or "").strip().lower()
    if status not in VALID_STATUSES:
        errors.append(f"status invalid '{row.get('status')}'")
    if errors:
        return None, errors
    return {
        "invoice_id": str(invoice_id),
        "customer_name": str(customer),
        "invoice_date": invoice_date.isoformat(),
        "amount": str(amount),
        "due_date": due_date.isoformat(),
        "status": str(status),
    }, []

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", default="practice-data.csv")
    ap.add_argument("--output", default="output/parsed_invoices.csv")
    ap.add_argument("--log", default="output/parser.log")
    args = ap.parse_args()
    output_path = Path(args.output)
    log_path = Path(args.log)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    logging.basicConfig(filename=log_path, level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s", force=True)
    logger = logging.getLogger("parser")
    valid, malformed = 0, 0
    with open(args.input, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        with open(output_path, "w", newline="", encoding="utf-8") as out:
            writer = csv.DictWriter(out, fieldnames=["invoice_id","customer_name","invoice_date","amount","due_date","status"])
            writer.writeheader()
            for i, row in enumerate(reader, start=2):
                parsed, errors = parse_row(row)
                if parsed:
                    writer.writerow(parsed)
                    valid += 1
                    logger.info(f"Row {i} OK: {parsed['invoice_id']}")
                else:
                    malformed += 1
                    msg = f"Row {i} MALFORMED: {row} | Reasons: {'; '.join(errors)}"
                    logger.warning(msg)
                    print(msg)
    summary = f"Done. Valid: {valid}, Malformed: {malformed}"
    logger.info(summary)
    print(summary)

if __name__ == "__main__":
    main()