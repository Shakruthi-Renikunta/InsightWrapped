import pandas as pd

file_path = "data/raw/online_retail.xlsx"

df = pd.read_excel(file_path)

print("Dataset loaded successfully!")
print("\nFirst 5 rows:")
print(df.head())

print("\nDataset shape:")
print(df.shape)

print("\nColumn names:")
print(df.columns.tolist())