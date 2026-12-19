
# Invoice CSV Parser

## 1. Project Overview

This project is a Python-based invoice CSV parser.

It reads invoice records, converts values into
appropriate data types, validates records and
logs malformed rows.

## 2. Technologies Used

- Python 3
- CSV module
- Datetime module
- Logging module
- Visual Studio Code

## 3. Input Fields

- invoice_id
- date
- customer_code
- quantity
- unit_price
- tax_rate

## 4. Project Workflow

1. Read the original CSV file.
2. Convert values into explicit data types.
3. Validate invoice records.
4. Identify malformed records.
5. Generate an error log.
6. Save valid invoices into an output CSV.

## 5. How to Run

1. Install Python.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Execute:

python parser.py

## 6. Validation

Three test scenarios were performed:

- Normal input
- Empty input
- Constraint violation

See validation-results.csv for test results.

## 7. Assumptions

See assumptions.md.

## 8. Limitations

The parser uses predefined validation rules.
It does not connect to external databases
or production invoice systems.
