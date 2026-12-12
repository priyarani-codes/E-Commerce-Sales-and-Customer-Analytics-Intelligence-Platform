
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

print("Starting Advanced Sales Visualization...")

# 1. Load dataset
df = pd.read_csv("data/clean_sales_data.csv")

# 2. Prepare data
df["InvoiceDate"] = pd.to_datetime(
    df["InvoiceDate"], errors="coerce"
)

df["Revenue"] = pd.to_numeric(
    df["Revenue"], errors="coerce"
)

df = df.dropna(
    subset=["InvoiceDate", "Revenue"]
)

# 3. Monthly sales analysis
df["Month"] = df["InvoiceDate"].dt.to_period("M").astype(str)

monthly_sales = (
    df.groupby("Month")["Revenue"]
    .sum()
    .reset_index()
)

# 4. Top 10 countries
country_sales = (
    df.groupby("Country")["Revenue"]
    .sum()
    .nlargest(10)
    .sort_values()
)

# 5. Top 10 customers
customer_sales = (
    df.groupby("CustomerID")["Revenue"]
    .sum()
    .nlargest(10)
    .sort_values()
)

# 6. Create output folder
Path("data").mkdir(exist_ok=True)

# 7. Chart 1: Monthly Revenue
plt.figure(figsize=(12, 6))

plt.plot(
    monthly_sales["Month"],
    monthly_sales["Revenue"],
    marker="o",
    linewidth=2
)

plt.title("Monthly Revenue Analysis")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()

plt.savefig(
    "data/monthly_revenue_analysis.png",
    dpi=300
)

plt.show()
plt.close()

# 8. Chart 2: Top 10 Countries
plt.figure(figsize=(10, 6))

country_sales.plot(kind="barh")

plt.title("Top 10 Countries by Revenue")
plt.xlabel("Revenue")
plt.ylabel("Country")
plt.tight_layout()

plt.savefig(
    "data/top_10_countries.png",
    dpi=300
)

plt.show()
plt.close()

# 9. Chart 3: Top 10 Customers
plt.figure(figsize=(10, 6))

customer_sales.plot(kind="barh")

plt.title("Top 10 Customers by Revenue")
plt.xlabel("Revenue")
plt.ylabel("Customer ID")
plt.tight_layout()

plt.savefig(
    "data/top_10_customers.png",
    dpi=300
)

plt.show()
plt.close()

# 10. Export monthly sales
monthly_sales.to_csv(
    "data/monthly_revenue_summary.csv",
    index=False
)

# 11. Final output
print("\nAdvanced Visualization Completed Successfully!")

print("\nFiles saved:")
print("1. monthly_revenue_analysis.png")
print("2. top_10_countries.png")
print("3. top_10_customers.png")
print("4. monthly_revenue_summary.csv")
