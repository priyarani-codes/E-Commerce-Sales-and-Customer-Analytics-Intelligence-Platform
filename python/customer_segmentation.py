
import pandas as pd
import numpy as np
from pathlib import Path

print("Starting Customer Segmentation Analysis...")

# 1. Load cleaned sales dataset
file_path = Path("data/clean_sales_data.csv")

if not file_path.exists():
    raise FileNotFoundError(
        "Dataset not found! Run this script from the main project folder."
    )

df = pd.read_csv(file_path)

# 2. Clean and prepare data
df["InvoiceDate"] = pd.to_datetime(
    df["InvoiceDate"], errors="coerce"
)

df["CustomerID"] = pd.to_numeric(
    df["CustomerID"], errors="coerce"
)

df["Quantity"] = pd.to_numeric(
    df["Quantity"], errors="coerce"
)

df["UnitPrice"] = pd.to_numeric(
    df["UnitPrice"], errors="coerce"
)

df = df.dropna(
    subset=["CustomerID", "InvoiceDate", "Quantity", "UnitPrice"]
)

# 3. Calculate Revenue
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

# 4. Keep valid sales transactions
df = df[
    (df["Quantity"] > 0) &
    (df["UnitPrice"] > 0) &
    (df["Revenue"] > 0)
].copy()

# 5. Set analysis date
snapshot_date = df["InvoiceDate"].max() + pd.Timedelta(days=1)

# 6. Calculate RFM metrics
rfm = df.groupby("CustomerID").agg(
    Recency=("InvoiceDate", lambda x:
             (snapshot_date - x.max()).days),

    Frequency=("InvoiceNo", "nunique"),

    Monetary=("Revenue", "sum")
).reset_index()

# 7. Create RFM Scores
rfm["R_Score"] = pd.qcut(
    rfm["Recency"].rank(method="first"),
    5,
    labels=[5, 4, 3, 2, 1]
).astype(int)

rfm["F_Score"] = pd.qcut(
    rfm["Frequency"].rank(method="first"),
    5,
    labels=[1, 2, 3, 4, 5]
).astype(int)

rfm["M_Score"] = pd.qcut(
    rfm["Monetary"].rank(method="first"),
    5,
    labels=[1, 2, 3, 4, 5]
).astype(int)

# 8. Calculate Overall RFM Score
rfm["RFM_Score"] = (
    rfm["R_Score"] +
    rfm["F_Score"] +
    rfm["M_Score"]
)

# 9. Customer Segmentation
def segment_customer(row):

    if row["RFM_Score"] >= 13:
        return "Champions"

    elif row["RFM_Score"] >= 10:
        return "Loyal Customers"

    elif row["RFM_Score"] >= 7:
        return "Potential Customers"

    else:
        return "At Risk"

rfm["Customer_Segment"] = rfm.apply(
    segment_customer,
    axis=1
)

# 10. Save results
output_path = Path("data/customer_rfm_analysis.csv")
rfm.to_csv(output_path, index=False)

# 11. Display summary
print("\n========== RFM ANALYSIS COMPLETED ==========")

print("\nTotal Customers:", len(rfm))

print("\nCustomer Segment Summary:")
print(
    rfm["Customer_Segment"]
    .value_counts()
)

print("\nRFM Analysis Preview:")
print(rfm.head(10))

print("\nOutput saved successfully at:")
print(output_path)

print("\n============================================")
