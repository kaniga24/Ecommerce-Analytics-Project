
import pandas as pd
import os

# Dataset path
input_file = "dataset/Online Retail.xlsx"

# Load dataset
print("Loading dataset...")
df = pd.read_excel(input_file)

print("Original dataset shape:", df.shape)

# Remove missing CustomerID
df = df.dropna(subset=["CustomerID"])

# Remove duplicate records
df = df.drop_duplicates()

# Remove cancelled invoices
df = df[~df["InvoiceNo"].astype(str).str.startswith("C")]

# Remove invalid quantity and price
df = df[(df["Quantity"] > 0) & (df["UnitPrice"] > 0)]

# Convert data types
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
df["CustomerID"] = df["CustomerID"].astype(int)

# Calculate revenue
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

# Save cleaned dataset
os.makedirs("dataset", exist_ok=True)
df.to_csv("dataset/cleaned_retail.csv", index=False)

print("Data cleaning completed!")
print("Cleaned dataset shape:", df.shape)
print("Cleaned file saved successfully!")
