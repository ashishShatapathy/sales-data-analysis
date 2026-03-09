import pandas as pd
import random

rows = 500

data = {
    "Order_ID": [f"ORD{1000+i}" for i in range(rows)],
    "Region": [random.choice(["East","West","North","South"]) for _ in range(rows)],
    "Category": [random.choice(["Technology","Furniture","Office Supplies"]) for _ in range(rows)],
    "Sales": [round(random.uniform(50,500),2) for _ in range(rows)],
    "Profit": [round(random.uniform(-50,200),2) for _ in range(rows)]
}

df = pd.DataFrame(data)

df.to_csv("sample_sales_500.csv", index=False)

print("CSV file created: sample_sales_500.csv")