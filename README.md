# Task 01 - Parse Invoice CSV | SWYNEX Python Developer Internship

## What this does
Reads `practice-data.csv` with explicit types and logs malformed rows.
- invoice_id: str, required
- customer_name: str, required
- invoice_date / due_date: date YYYY-MM-DD
- amount: Decimal, must be > 0
- status: paid / pending / overdue only

## Workflow
practice-data.csv -> parser.py -> output/parsed_invoices.csv + output/parser.log

## How to run
python parser.py

## Validation - 3 cases
1. Valid row INV-001 - Expected: accepted. Observed: accepted in parsed_invoices.csv. Evidence: parser.log Row 2 OK.
2. Invalid date INV-003 - Expected: rejected, logged. Observed: rejected, not in output. Evidence: log says invalid date 'not-a-date'.
3. Invalid amount INV-004 - Expected: rejected, logged. Observed: rejected. Evidence: log says amount invalid number 'INVALID_AMOUNT'.
4. Missing customer INV-005 - Expected: rejected. Observed: rejected. Evidence: log says customer_name missing.

Result: 7 rows in, 4 valid, 3 malformed.

## Assumptions / Limitations
- Synthetic data only, no real client data.
- Dates must be YYYY-MM-DD.
- No credentials in files. Local run only.