import pandas as pd

file_path = "data/Online Retail.xlsx"

df = pd.read_excel(file_path)

print(df.head())
print(df.shape)
print(df.columns)
print("\nMissing Values:")
print(df.isnull().sum())

print("\nData Types:")
print(df.dtypes)
print("\nMissing Values:")
print(df.isnull().sum())
print("\nMissing Values:")
print(df.isnull().sum())
print("\nData Types:")
print(df.dtypes)
# Remove rows where CustomerID is missing
df = df.dropna(subset=["CustomerID"])

print("\nShape after cleaning:")
print(df.shape)
# Remove rows with missing Description
df = df.dropna(subset=["Description"])

print("\nShape after removing missing descriptions:")
print(df.shape)
print("\nDuplicate Rows:")
print(df.duplicated().sum())
# Remove duplicate rows
df = df.drop_duplicates()

print("\nShape after removing duplicates:")
print(df.shape)
print("\nNegative Quantity:")
print((df["Quantity"] < 0).sum())

print("\nNegative UnitPrice:")
print((df["UnitPrice"] < 0).sum())
print("\nQuantity Summary:")
print(df["Quantity"].describe())
# Check return/cancellation transactions
returns = df[df["Quantity"] < 0]

print("\nReturn/Cancellation Transactions:")
print(returns.head())

print("\nNumber of return/cancellation transactions:", len(returns))
# Separate sales and return/cancellation transactions
sales_df = df[df["Quantity"] > 0].copy()
returns_df = df[df["Quantity"] < 0].copy()

print("\nSales Transactions:", len(sales_df))
print("Return/Cancellation Transactions:", len(returns_df))

# Check the separated data
print("\nSales Data:")
print(sales_df.head())

print("\nReturns Data:")
print(returns_df.head())
# Calculate revenue
sales_df["Revenue"] = sales_df["Quantity"] * sales_df["UnitPrice"]

print("\nRevenue Summary:")
print(sales_df["Revenue"].describe())

print("\nTotal Revenue:", sales_df["Revenue"].sum())
# Revenue validation
print("\nRevenue Validation:")

print("Zero Quantity:", (sales_df["Quantity"] == 0).sum())
print("Negative Quantity:", (sales_df["Quantity"] < 0).sum())
print("Zero Unit Price:", (sales_df["UnitPrice"] == 0).sum())
print("Negative Unit Price:", (sales_df["UnitPrice"] < 0).sum())
print("Negative Revenue:", (sales_df["Revenue"] < 0).sum())
# Investigate zero-price transactions
zero_price = sales_df[sales_df["UnitPrice"] == 0]

print("\nZero Price Transactions:")
print(zero_price.head(10))

print("\nNumber of Zero Price Transactions:", len(zero_price))

print("\nZero Price Products:")
print(zero_price["Description"].value_counts().head(10))
# Check zero-price transactions
zero_price = sales_df[sales_df["UnitPrice"] == 0]

print("\nZero Price Transactions:")
print(zero_price[["InvoiceNo", "Description", "Quantity", "UnitPrice", "Country"]].head(10))

print("\nZero Price Transaction Count:", len(zero_price))
# ==========================================
# STEP 6: ZERO PRICE TRANSACTION CHECK
# ==========================================

zero_price = sales_df[sales_df["UnitPrice"] == 0]

print("\nZero Price Transaction Count:", len(zero_price))

print("\nZero Price Transactions:")
print(
    zero_price[
        ["InvoiceNo", "Description", "Quantity", "UnitPrice", "Country"]
    ].head(10)
)


# ==========================================
# STEP 7: CREATE CLEAN SALES DATA
# ==========================================

# Remove zero-price transactions from sales analysis
clean_sales_df = sales_df[sales_df["UnitPrice"] > 0].copy()

print("\nClean Sales Transactions:", len(clean_sales_df))
print("Removed Zero Price Transactions:", len(sales_df) - len(clean_sales_df))


# ==========================================
# STEP 8: FINAL REVENUE CALCULATION
# ==========================================

clean_sales_df["Revenue"] = (
    clean_sales_df["Quantity"] * clean_sales_df["UnitPrice"]
)

total_revenue = clean_sales_df["Revenue"].sum()

print("\nFinal Revenue:", total_revenue)


# ==========================================
# STEP 9: CUSTOMER ANALYSIS
# ==========================================

customer_revenue = (
    clean_sales_df.groupby("CustomerID")["Revenue"]
    .sum()
    .sort_values(ascending=False)
)

print("\nTop 10 Customers by Revenue:")
print(customer_revenue.head(10))


# ==========================================
# STEP 10: PRODUCT ANALYSIS
# ==========================================

product_revenue = (
    clean_sales_df.groupby("Description")["Revenue"]
    .sum()
    .sort_values(ascending=False)
)

print("\nTop 10 Products by Revenue:")
print(product_revenue.head(10))


# ==========================================
# STEP 11: COUNTRY ANALYSIS
# ==========================================

country_revenue = (
    clean_sales_df.groupby("Country")["Revenue"]
    .sum()
    .sort_values(ascending=False)
)

print("\nTop 10 Countries by Revenue:")
print(country_revenue.head(10))


# ==========================================
# STEP 12: QUANTITY ANALYSIS
# ==========================================

product_quantity = (
    clean_sales_df.groupby("Description")["Quantity"]
    .sum()
    .sort_values(ascending=False)
)

print("\nTop 10 Products by Quantity Sold:")
print(product_quantity.head(10))


# ==========================================
# STEP 13: FINAL DATA SUMMARY
# ==========================================

print("\n================================")
print("FINAL DATA SUMMARY")
print("================================")

print("Original Transactions:", len(df))
print("Return/Cancellation Transactions:", len(returns_df))
print("Sales Transactions:", len(sales_df))
print("Zero Price Transactions:", len(zero_price))
print("Clean Sales Transactions:", len(clean_sales_df))
print("Unique Customers:", clean_sales_df["CustomerID"].nunique())
print("Unique Products:", clean_sales_df["Description"].nunique())
print("Unique Countries:", clean_sales_df["Country"].nunique())
print("Final Revenue:", clean_sales_df["Revenue"].sum())
# ==========================================
# STEP 14: MONTHLY SALES ANALYSIS
# ==========================================

# Convert InvoiceDate to datetime
clean_sales_df["InvoiceDate"] = pd.to_datetime(
    clean_sales_df["InvoiceDate"]
)

# Create Month column
clean_sales_df["Month"] = clean_sales_df["InvoiceDate"].dt.to_period("M")

# Monthly revenue
monthly_revenue = (
    clean_sales_df.groupby("Month")["Revenue"]
    .sum()
    .sort_index()
)

print("\n================================")
print("MONTHLY REVENUE")
print("================================")
print(monthly_revenue)


# ==========================================
# STEP 15: MONTHLY TRANSACTION ANALYSIS
# ==========================================

monthly_transactions = (
    clean_sales_df.groupby("Month")["InvoiceNo"]
    .nunique()
    .sort_index()
)

print("\n================================")
print("MONTHLY TRANSACTIONS")
print("================================")
print(monthly_transactions)


# ==========================================
# STEP 16: MONTHLY QUANTITY SOLD
# ==========================================

monthly_quantity = (
    clean_sales_df.groupby("Month")["Quantity"]
    .sum()
    .sort_index()
)

print("\n================================")
print("MONTHLY QUANTITY SOLD")
print("================================")
print(monthly_quantity)


# ==========================================
# STEP 17: AVERAGE ORDER VALUE
# ==========================================

monthly_aov = (
    clean_sales_df.groupby("Month")["Revenue"].sum()
    / clean_sales_df.groupby("Month")["InvoiceNo"].nunique()
)

print("\n================================")
print("MONTHLY AVERAGE ORDER VALUE")
print("================================")
print(monthly_aov)
# ==========================================
# STEP 18: TOP 10 CUSTOMERS
# ==========================================

top_customers = (
    clean_sales_df.groupby("CustomerID")["Revenue"]
    .sum()
    .sort_values(ascending=False)
)

print("\n================================")
print("TOP 10 CUSTOMERS BY REVENUE")
print("================================")
print(top_customers.head(10))


# ==========================================
# STEP 19: TOP 10 PRODUCTS BY REVENUE
# ==========================================

top_products = (
    clean_sales_df.groupby("Description")["Revenue"]
    .sum()
    .sort_values(ascending=False)
)

print("\n================================")
print("TOP 10 PRODUCTS BY REVENUE")
print("================================")
print(top_products.head(10))


# ==========================================
# STEP 20: TOP 10 PRODUCTS BY QUANTITY
# ==========================================

top_quantity_products = (
    clean_sales_df.groupby("Description")["Quantity"]
    .sum()
    .sort_values(ascending=False)
)

print("\n================================")
print("TOP 10 PRODUCTS BY QUANTITY")
print("================================")
print(top_quantity_products.head(10))


# ==========================================
# STEP 21: COUNTRY PERFORMANCE
# ==========================================

country_analysis = (
    clean_sales_df.groupby("Country")
    .agg(
        Revenue=("Revenue", "sum"),
        Quantity=("Quantity", "sum"),
        Transactions=("InvoiceNo", "nunique"),
        Customers=("CustomerID", "nunique")
    )
    .sort_values("Revenue", ascending=False)
)

print("\n================================")
print("TOP 10 COUNTRIES BY REVENUE")
print("================================")
print(country_analysis.head(10))


# ==========================================
# STEP 22: OVERALL BUSINESS KPIs
# ==========================================

total_orders = clean_sales_df["InvoiceNo"].nunique()
total_customers = clean_sales_df["CustomerID"].nunique()
total_products = clean_sales_df["Description"].nunique()
total_quantity = clean_sales_df["Quantity"].sum()
average_order_value = total_revenue / total_orders

print("\n================================")
print("OVERALL BUSINESS KPIs")
print("================================")

print("Total Revenue:", total_revenue)
print("Total Orders:", total_orders)
print("Total Customers:", total_customers)
print("Total Products:", total_products)
print("Total Quantity Sold:", total_quantity)
print("Average Order Value:", average_order_value)
# ==========================================
# STEP 23: EDA CHARTS
# ==========================================

import matplotlib.pyplot as plt


# Monthly Revenue Trend
monthly_revenue.plot(kind="line", marker="o")

plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# Monthly Transactions Trend
monthly_transactions.plot(kind="bar")

plt.title("Monthly Transactions")
plt.xlabel("Month")
plt.ylabel("Number of Orders")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# Top 10 Products by Revenue
top_products.head(10).sort_values().plot(kind="barh")

plt.title("Top 10 Products by Revenue")
plt.xlabel("Revenue")
plt.ylabel("Product")
plt.tight_layout()
plt.show()


# Top 10 Countries by Revenue
country_analysis["Revenue"].head(10).sort_values().plot(kind="barh")

plt.title("Top 10 Countries by Revenue")
plt.xlabel("Revenue")
plt.ylabel("Country")
plt.tight_layout()
plt.show()
# ==========================================
# STEP 24: RFM CUSTOMER ANALYSIS
# ==========================================

import pandas as pd

# Reference date
reference_date = clean_sales_df["InvoiceDate"].max() + pd.Timedelta(days=1)

# Create RFM table
rfm = clean_sales_df.groupby("CustomerID").agg(
    Recency=(
        "InvoiceDate",
        lambda x: (reference_date - x.max()).days
    ),
    Frequency=("InvoiceNo", "nunique"),
    Monetary=("Revenue", "sum")
)

print("\n================================")
print("RFM CUSTOMER ANALYSIS")
print("================================")

print("\nRFM Summary:")
print(rfm.describe())

print("\nTop 10 Customers by Monetary Value:")
print(rfm.sort_values("Monetary", ascending=False).head(10))


# ==========================================
# STEP 25: RFM SCORES
# ==========================================

# Recency: lower is better
rfm["R_Score"] = pd.qcut(
    rfm["Recency"],
    4,
    labels=[4, 3, 2, 1],
    duplicates="drop"
)

# Frequency: higher is better
rfm["F_Score"] = pd.qcut(
    rfm["Frequency"].rank(method="first"),
    4,
    labels=[1, 2, 3, 4]
)

# Monetary: higher is better
rfm["M_Score"] = pd.qcut(
    rfm["Monetary"].rank(method="first"),
    4,
    labels=[1, 2, 3, 4]
)

# Convert scores to integers
rfm["R_Score"] = rfm["R_Score"].astype(int)
rfm["F_Score"] = rfm["F_Score"].astype(int)
rfm["M_Score"] = rfm["M_Score"].astype(int)

# Combined RFM Score
rfm["RFM_Score"] = (
    rfm["R_Score"]
    + rfm["F_Score"]
    + rfm["M_Score"]
)

print("\n================================")
print("RFM SCORES")
print("================================")

print(rfm.head(10))


# ==========================================
# STEP 26: CUSTOMER SEGMENTS
# ==========================================

def segment_customer(row):
    score = row["RFM_Score"]

    if score >= 10:
        return "Champions"
    elif score >= 8:
        return "Loyal Customers"
    elif score >= 6:
        return "Potential Loyalists"
    elif score >= 4:
        return "At Risk"
    else:
        return "Lost Customers"


rfm["Customer_Segment"] = rfm.apply(
    segment_customer,
    axis=1
)

print("\n================================")
print("CUSTOMER SEGMENTS")
print("================================")

print(
    rfm["Customer_Segment"]
    .value_counts()
)

print("\nCustomer Segment Revenue:")
print(
    rfm.groupby("Customer_Segment")["Monetary"]
    .sum()
    .sort_values(ascending=False)
)
# ==========================================
# STEP 27: CUSTOMER SEGMENT CHART
# ==========================================

segment_counts = rfm["Customer_Segment"].value_counts()

segment_counts.plot(kind="bar")

plt.title("Customer Segments")
plt.xlabel("Customer Segment")
plt.ylabel("Number of Customers")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# ==========================================
# STEP 28: SEGMENT REVENUE
# ==========================================

segment_revenue = (
    rfm.groupby("Customer_Segment")["Monetary"]
    .sum()
    .sort_values(ascending=False)
)

print("\n================================")
print("REVENUE BY CUSTOMER SEGMENT")
print("================================")

print(segment_revenue)


segment_revenue.plot(kind="bar")

plt.title("Revenue by Customer Segment")
plt.xlabel("Customer Segment")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
# ==========================================
# STEP 29: EXPORT CLEAN SALES DATA
# ==========================================

# Save cleaned sales data for SQL analysis
clean_sales_df.to_csv(
    "data/clean_sales_data.csv",
    index=False
)

# Save RFM customer analysis
rfm.to_csv(
    "data/rfm_customer_analysis.csv",
    index=True
)

print("\n================================")
print("DATA EXPORT COMPLETE")
print("================================")

print("Clean sales data saved to:")
print("data/clean_sales_data.csv")

print("RFM analysis saved to:")
print("data/rfm_customer_analysis.csv")