
import pandas as pd
import matplotlib.pyplot as plt
import os

# Load cleaned dataset
df = pd.read_csv("dataset/cleaned_retail.csv")

# Create reports folder
os.makedirs("reports", exist_ok=True)

# 1. Total Revenue
total_revenue = df["Revenue"].sum()

# 2. Total Orders
total_orders = df["InvoiceNo"].nunique()

# 3. Total Customers
total_customers = df["CustomerID"].nunique()

# 4. Total Products Sold
total_products = df["Quantity"].sum()

print("\n===== E-COMMERCE SALES ANALYSIS =====")
print("Total Revenue:", round(total_revenue, 2))
print("Total Orders:", total_orders)
print("Total Customers:", total_customers)
print("Total Products Sold:", total_products)

# 5. Top 10 Products
top_products = (
    df.groupby("Description")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\n===== TOP 10 PRODUCTS =====")
print(top_products)

# 6. Country-wise Revenue
country_sales = (
    df.groupby("Country")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\n===== TOP 10 COUNTRIES =====")
print(country_sales)

# 7. Monthly Revenue
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
df["Month"] = df["InvoiceDate"].dt.to_period("M").astype(str)

monthly_sales = df.groupby("Month")["Revenue"].sum()

plt.figure(figsize=(12, 6))
monthly_sales.plot(marker="o")
plt.title("Monthly Revenue Analysis")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("reports/monthly_revenue.png")
plt.show()

print("\nAnalysis completed successfully!")
print("Chart saved in reports folder.")
