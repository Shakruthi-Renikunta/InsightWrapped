import sqlite3

# Connect to database
conn = sqlite3.connect("insightwrapped.db")

# Read all SQL queries
with open("sql/queries.sql", "r") as file:
    sql_content = file.read()

# Split and execute individual queries
queries = [
    q.strip()
    for q in sql_content.split(";")
    if q.strip()
]
for i, query in enumerate(queries, start=1):

    query = "\n".join(
        line for line in query.splitlines()
        if not line.strip().startswith("--")
    ).strip()

    if not query.upper().startswith("SELECT"):
        continue

    print(f"\n{'='*60}")
    print(f"QUERY {i} RESULTS")
    print("="*60)

    cursor = conn.execute(query)

    headers = [column[0] for column in cursor.description]

    print(" | ".join(headers))
    print("-" * 60)

    for row in cursor.fetchall():
        print(" | ".join(str(value) for value in row))
        
        # QUERY 6: Total Unique Customers

query = """
SELECT COUNT(DISTINCT "Customer ID") AS Total_Customers
FROM retail_sales
WHERE "Customer ID" IS NOT NULL;
"""

cursor = conn.execute(query)

result = cursor.fetchone()

print("\n" + "=" * 50)
print("QUERY 6: TOTAL UNIQUE CUSTOMERS")
print("=" * 50)

print("Total Customers:", result[0])

conn.close()