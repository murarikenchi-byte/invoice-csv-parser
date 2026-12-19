
import csv
from datetime import date
import logging

logging.basicConfig(
    filename="error.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s",
    filemode="w"
)

invoices = []
errors = []

with open("input/practice-data.csv", "r", newline="", encoding="utf-8") as file:

    reader = csv.DictReader(file)

    for row_number, row in enumerate(reader, start=2):

        try:
            # Check required text fields
            if not row["invoice_id"].strip():
                raise ValueError("Missing invoice ID")

            if not row["customer_code"].strip():
                raise ValueError("Missing customer code")

            # Convert data types
            invoice_date = date.fromisoformat(row["date"])
            quantity = int(row["quantity"])
            unit_price = float(row["unit_price"])
            tax_rate = float(row["tax_rate"])

            # Validate numeric values
            if quantity <= 0:
                raise ValueError("Quantity must be positive")

            if unit_price < 0:
                raise ValueError("Unit price cannot be negative")

            if not 0 <= tax_rate <= 100:
                raise ValueError("Tax rate must be between 0 and 100")

            # Create validated invoice
            invoice = {
                "invoice_id": row["invoice_id"].strip(),
                "date": invoice_date,
                "customer_code": row["customer_code"].strip(),
                "quantity": quantity,
                "unit_price": unit_price,
                "tax_rate": tax_rate
            }

            invoices.append(invoice)

        except (ValueError, TypeError) as error:
            errors.append({
                "row": row_number,
                "invoice_id": row.get("invoice_id", ""),
                "reason": str(error)
            })
            logging.error(
               "Row %s | Invoice: %s | %s",
                row_number,
                row.get("invoice_id", ""),
                error
                   )           





# Save valid invoices into an output CSV file

fieldnames = [
    "invoice_id",
    "date",
    "customer_code",
    "quantity",
    "unit_price",
    "tax_rate"
]

with open("output/valid-invoices.csv", "w", newline="", encoding="utf-8") as file:

    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()

    for invoice in invoices:
        output_row = invoice.copy()
        output_row["date"] = invoice["date"].isoformat()

        writer.writerow(output_row)

print("Output file created successfully!")


print("Total valid invoices:", len(invoices))
print("Total malformed rows:", len(errors))

print("\nErrors:")
for error in errors:
    print(error)
