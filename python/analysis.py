import pandas as pd

# Load original dataset
df = pd.read_excel("data/raw/online_retail.xlsx")

print("Original records:", len(df))

# Remove exact duplicates
df = df.drop_duplicates()

# Remove records without product descriptions
df = df.dropna(subset=["Description"])

# Convert invoice dates
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# Separate cancelled transactions
cancelled = df[
    df["Invoice"].astype(str).str.startswith("C")
].copy()

# Keep valid positive sales
sales = df[
    (~df["Invoice"].astype(str).str.startswith("C")) &
    (df["Quantity"] > 0) &
    (df["Price"] > 0)
].copy()

# Calculate revenue
sales["Revenue"] = sales["Quantity"] * sales["Price"]

# Save cleaned dataset
sales.to_csv(
    "data/processed/retail_cleaned.csv",
    index=False
)

print("\nCleaning completed!")
print("Valid sales records:", len(sales))
print("Cancelled records:", len(cancelled))
print("Missing customer IDs:", sales["Customer ID"].isnull().sum())
print("Cleaned dataset saved successfully!")