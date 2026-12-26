
import pandas as pd
import sqlite3
from pathlib import Path

# Project folder location
BASE_DIR = Path(__file__).resolve().parent.parent

# CSV folder and database location
CSV_FOLDER = BASE_DIR / "dataset" / "Cleaned"
DB_PATH = BASE_DIR / "Database" / "delivery_performance.db"

# Connect to SQLite database
conn = sqlite3.connect(DB_PATH)

# Find all cleaned CSV files
csv_files = list(CSV_FOLDER.glob("*.csv"))

if not csv_files:
    print("No CSV files found!")
else:
    for file in csv_files:

        # Read CSV file
        df = pd.read_csv(file)

        # Create table name from CSV filename
        table_name = file.stem.lower()

        # Import data into SQLite
        df.to_sql(
            table_name,
            conn,
            if_exists="replace",
            index=False
        )

        print(f"Imported: {table_name} | Rows: {len(df)}")

    print("\nAll CSV files imported successfully!")

# Close database connection
conn.close()
