import sqlite3

conn = sqlite3.connect("sales.db")
cursor = conn.cursor()

# Query 1 - Total sales per product
print("\n📦 Total sales by product:")
cursor.execute("""
    SELECT product, 
           COUNT(*) as total_orders,
           ROUND(SUM(total), 2) as revenue
    FROM sales
    GROUP BY product
    ORDER BY revenue DESC
""")
for row in cursor.fetchall():
    print(row)

# Query 2 - Best performing region
print("\n🌍 Revenue by region:")
cursor.execute("""
    SELECT region,
           ROUND(SUM(total), 2) as revenue
    FROM sales
    GROUP BY region
    ORDER BY revenue DESC
""")
for row in cursor.fetchall():
    print(row)

# Query 3 - Monthly sales trend
print("\n📅 Monthly revenue trend:")
cursor.execute("""
    SELECT strftime('%Y-%m', date) as month,
           ROUND(SUM(total), 2) as revenue
    FROM sales
    GROUP BY month
    ORDER BY month
""")
for row in cursor.fetchall():
    print(row)

conn.close()