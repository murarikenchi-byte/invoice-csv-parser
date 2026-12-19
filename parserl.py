import csv
import logging
from datetime import date

invoices=[]
errors=[]

with open("input/practice-data.csv","r") as file:
    reader=csv.DictReader(file)
    for row_number,row in enumerate(reader,start=2):
     try:
        if not row["invoice_id"].strip():
           raise ValueError("invalid invoice(missing invoice id)")
        if not row["customer_code"].strip():
           raise ValueError("missing customer code")
        invoice_date=date.fromisoformat(row["date"])
        quantity=int(row["quantity"])
        tax_rate=float(row["tax_rate"])
        unit_price=float(row["unit_price"])

        if quantity<=0:
           raise ValueError("Quantity Must Be Positive")
      
        if not 0<=tax_rate<=100 :
           raise ValueError("tax rate must be between 0 and 100")
        if unit_price<0:
           raise ValueError("unit_price must be positive ")

        # Create validated invoice
        invoice={
           "invoice_id":row["invoice_id"].strip(),
           "date":invoice_date,
           "customer_code":row["customer_code"].strip(),
           "quantity":quantity,
           "unit_price":unit_price,
           "tax rate":tax_rate
        }
        invoices.append(invoice)

     except (ValueError,TypeError) as error:
        errors.append({
           "row ":row_number,
           "invoice id":row.get("invoice_id",""),
           "reason":str(error)

        })
        logging.error(
           "ROW %s| Invoice:%s | %s ",
           row_number,
           row.get("invoice_id",""),
           error
        )


fieldnames=[
    "invoice_id",
    "date",
    "customer_code",
    "quantity",
    "unit_price",
    "tax rate"
]



with open("output/output-VALID-invoices.csv","w",newline="",encoding="utf-8") as file:
   writer=csv.DictWriter(file,fieldnames=fieldnames)
   writer.writeheader
   for invocie in invoices:
      output_row=invoice.copy()
      output_row["date"]=output_row["date"].isoformat()
      writer.writerow(output_row)

print("output file created succesfull !")
print("total valid invoice:", len(invoices))
print("total malformed rows: ",len(errors))

for error in errors:
   print(error) 


        
        
        
    
       



        
      
        
  
 