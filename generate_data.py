import csv
import random
from datetime import datetime, timedelta

# Sample data to pick from
products = ["Laptop", "Mouse", "Keyboard", "Monitor", "Headphones"]
regions = ["North", "South", "East", "West"]

# Generate 100 rows of fake sales data
rows = []
for i in range(1, 101):
    date = datetime(2024, 1, 1) + timedelta(days=random.randint(0, 364))
    rows.append({
        "order_id": i,
        "product": random.choice(products),
        "region": random.choice(regions),
        "quantity": random.randint(1, 10),
        "price": round(random.uniform(10.0, 500.0), 2),
        "date": date.strftime("%Y-%m-%d")
    })

# Write to a CSV file
with open("sales_data.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)

print("✅ sales_data.csv created with 100 rows!")