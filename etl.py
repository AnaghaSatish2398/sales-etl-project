import csv
import sqlite3

# --- EXTRACT ---
# Read the CSV file
rows = []
with open("sales_data.csv", "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        rows.append(row)

print(f"✅ Extracted {len(rows)} rows from CSV")

# --- TRANSFORM ---
# Clean and convert data types
transformed = []
for row in rows:
    transformed.append({
        "order_id": int(row["order_id"]),
        "product": row["product"].strip(),
        "region": row["region"].strip(),
        "quantity": int(row["quantity"]),
        "price": float(row["price"]),
        "total": round(int(row["quantity"]) * float(row["price"]), 2),
        "date": row["date"]
    })

print(f"✅ Transformed {len(transformed)} rows — added 'total' column")

# --- LOAD ---
# Create a SQLite database and load the data
conn = sqlite3.connect("sales.db")
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS sales (
        order_id INTEGER,
        product TEXT,
        region TEXT,
        quantity INTEGER,
        price REAL,
        total REAL,
        date TEXT
    )
""")

for row in transformed:
    cursor.execute("""
        INSERT INTO sales VALUES (
            :order_id, :product, :region, :quantity, :price, :total, :date
        )
    """, row)

conn.commit()
conn.close()

print("✅ Loaded data into sales.db database!")