
import sqlite3

# Connect to database
conn = sqlite3.connect("idempotency_demo.db")
cursor = conn.cursor()

# Create sales table
cursor.execute("""
CREATE TABLE IF NOT EXISTS sales (
    transaction_id INTEGER PRIMARY KEY,
    order_date TEXT,
    amount REAL
)
""")

# Sample extracted data
sales_data = [
    (1, "2026-11-30", 600),
    (2, "2026-11-30", 750),
    (3, "2026-11-30", 400),
    (4, "2026-11-30", 900)
]

# Partition to load
load_date = "2026-11-30"

# Step 1: Delete existing partition
cursor.execute(
    "DELETE FROM sales WHERE order_date = ?",
    (load_date,)
)

# Step 2: Insert latest data
cursor.executemany("""
INSERT INTO sales (transaction_id, order_date, amount)
VALUES (?, ?, ?)
""", sales_data)

# Commit changes
conn.commit()

# Verify row count
cursor.execute("SELECT COUNT(*) FROM sales")
count = cursor.fetchone()[0]

print("Loaded rows:", count)

# Display records
cursor.execute("SELECT * FROM sales")
for row in cursor.fetchall():
    print(row)

conn.close()
