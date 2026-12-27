
import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

# Load cleaned data
df = pd.read_csv("dataset/cleaned_retail.csv")

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# Reference date
reference_date = df["InvoiceDate"].max() + pd.Timedelta(days=1)

# Create RFM table
rfm = df.groupby("CustomerID").agg({
    "InvoiceDate": lambda x: (reference_date - x.max()).days,
    "InvoiceNo": "nunique",
    "Revenue": "sum"
})

rfm.columns = ["Recency", "Frequency", "Monetary"]

# Handle skewed values
rfm_scaled = np.log1p(rfm)

# Standardize data
scaler = StandardScaler()
rfm_scaled = scaler.fit_transform(rfm_scaled)

# Apply K-Means
kmeans = KMeans(n_clusters=4, random_state=42, n_init=10)
rfm["Cluster"] = kmeans.fit_predict(rfm_scaled)

# Save results
rfm.to_csv("dataset/customer_segments.csv")

print("Customer Segmentation Completed!")
print("\nCustomer count in each cluster:")
print(rfm["Cluster"].value_counts().sort_index())

print("\nCluster-wise RFM averages:")
print(rfm.groupby("Cluster")[["Recency", "Frequency", "Monetary"]].mean())
