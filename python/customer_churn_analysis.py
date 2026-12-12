
import pandas as pd
from pathlib import Path

print("Starting Customer Churn Analysis...")

# 1. Load dataset
df = pd.read_csv("data/clean_sales_data.csv")

# 2. Prepare data
df["InvoiceDate"] = pd.to_datetime(
    df["InvoiceDate"], errors="coerce"
)

df["CustomerID"] = pd.to_numeric(
    df["CustomerID"], errors="coerce"
)

df["Revenue"] = pd.to_numeric(
    df["Revenue"], errors="coerce"
)

df = df.dropna(
    subset=["InvoiceDate", "CustomerID"]
)

# 3. Set analysis date
analysis_date = df["InvoiceDate"].max() + pd.Timedelta(days=1)

# 4. Calculate customer activity
customer_data = df.groupby("CustomerID").agg(
    Last_Purchase=("InvoiceDate", "max"),
    Total_Orders=("InvoiceNo", "nunique"),
    Total_Revenue=("Revenue", "sum")
).reset_index()

# 5. Calculate inactive days
customer_data["Inactive_Days"] = (
    analysis_date - customer_data["Last_Purchase"]
).dt.days

# 6. Define activity categories
def classify_customer(days):

    if days <= 30:
        return "Active"

    elif days <= 90:
        return "Needs Attention"

    else:
        return "Inactive"

customer_data["Customer_Status"] = (
    customer_data["Inactive_Days"].apply(classify_customer)
)

# 7. Save results
Path("data").mkdir(exist_ok=True)

customer_data.to_csv(
    "data/customer_churn_analysis.csv",
    index=False
)

# 8. Display summary
print("\nCustomer Churn Analysis Completed!")

print("\nCustomer Status Summary:")
print(customer_data["Customer_Status"].value_counts())

print("\nTotal Customers:", len(customer_data))

print("\nAnalysis Preview:")
print(customer_data.head(10))

print("\nSaved: data/customer_churn_analysis.csv")
