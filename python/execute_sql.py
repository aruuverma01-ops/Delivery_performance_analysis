
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DB_PATH = BASE_DIR / "Database" / "Delivery_Performance.db"
SQL_PATH = BASE_DIR / "sql" / "01_table_verification.sql"

# Connect to database
conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# Read SQL file
with open(SQL_PATH, "r", encoding="utf-8") as file:
    query = file.read()

# Execute SQL query
cursor.execute(query)

# Display results
print("\nDATABASE TABLES")
print("-" * 35)
for row in cursor.fetchall():
    print(row[0])

print("\nQuery executed successfully!")

conn.close()
