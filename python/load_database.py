import pandas as pd
import sqlite3

# Read cleaned dataset
df = pd.read_csv("data/processed/retail_cleaned.csv")

# Create SQLite database
conn = sqlite3.connect("insightwrapped.db")

# Create SQL table
df.to_sql(
    "retail_sales",
    conn,
    if_exists="replace",
    index=False
)

print("Database created successfully!")

# Verify records
result = pd.read_sql(
    "SELECT COUNT(*) AS total_records FROM retail_sales",
    conn
)

print(result)

conn.close()