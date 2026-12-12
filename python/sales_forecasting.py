
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

print("Starting Sales Forecasting...")

# 1. Load dataset
df = pd.read_csv("data/clean_sales_data.csv")

# 2. Prepare data
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
df["Revenue"] = pd.to_numeric(df["Revenue"], errors="coerce")
df = df.dropna(subset=["InvoiceDate", "Revenue"])

# 3. Calculate monthly sales
df["Month"] = df["InvoiceDate"].dt.to_period("M")

monthly_sales = (
    df.groupby("Month")["Revenue"]
    .sum()
    .sort_index()
)

# Include missing months as zero
all_months = pd.period_range(
    monthly_sales.index.min(),
    monthly_sales.index.max(),
    freq="M"
)

monthly_sales = monthly_sales.reindex(
    all_months, fill_value=0
)

# 4. Prepare data for trend calculation
x = np.arange(len(monthly_sales))
y = monthly_sales.values

# 5. Calculate linear trend
slope, intercept = np.polyfit(x, y, 1)

# 6. Forecast next 3 months
future_x = np.arange(
    len(monthly_sales),
    len(monthly_sales) + 3
)

forecast_values = slope * future_x + intercept
forecast_values = np.maximum(forecast_values, 0)

future_months = pd.period_range(
    monthly_sales.index[-1] + 1,
    periods=3,
    freq="M"
)

forecast = pd.DataFrame({
    "Month": future_months.astype(str),
    "Forecast_Revenue": forecast_values
})

# 7. Save forecast results
Path("data").mkdir(exist_ok=True)
forecast.to_csv(
    "data/sales_forecast.csv",
    index=False
)

# 8. Create visualization
plt.figure(figsize=(12, 6))

plt.plot(
    monthly_sales.index.astype(str),
    monthly_sales.values,
    marker="o",
    label="Actual Revenue"
)

plt.plot(
    future_months.astype(str),
    forecast_values,
    marker="o",
    linestyle="--",
    label="Forecast Revenue"
)

plt.title("Monthly Sales Forecast")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig(
    "data/sales_forecast_chart.png",
    dpi=300
)

plt.show()

# 9. Display results
print("\nSales Forecast Completed Successfully!")
print("\nNext 3 Months Forecast:")
print(forecast)

print("\nFiles saved:")
print("data/sales_forecast.csv")
print("data/sales_forecast_chart.png")
