
import streamlit as st
import pandas as pd
from pathlib import Path

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------
st.set_page_config(
    page_title="E-Commerce Analytics Dashboard",
    page_icon="🛒",
    layout="wide"
)

BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"

st.title("🛒 E-Commerce Sales & Customer Analytics")
st.caption(
    "Interactive Business Intelligence Dashboard | "
    "Sales Performance • Customer Intelligence • Forecasting"
)

# --------------------------------------------------
# DATA LOADING
# --------------------------------------------------
@st.cache_data
def load_csv(file_path):
    return pd.read_csv(file_path)


def load_optional_csv(file_name):
    file_path = DATA_DIR / file_name

    if file_path.exists():
        try:
            return load_csv(file_path)
        except Exception as e:
            st.warning(f"Unable to load {file_name}: {e}")
            return None

    return None


sales_path = DATA_DIR / "clean_sales_data.csv"

if not sales_path.exists():
    st.error("clean_sales_data.csv was not found.")
    st.stop()

try:
    df = load_csv(sales_path)
except Exception as e:
    st.error(f"Unable to load sales data: {e}")
    st.stop()

# --------------------------------------------------
# FIND COLUMNS
# --------------------------------------------------
def find_column(data, possible_names):
    for name in possible_names:
        for column in data.columns:
            if str(column).strip().lower() == name.lower():
                return column
    return None


revenue_col = find_column(df, ["Revenue", "Total Revenue"])
customer_col = find_column(df, ["CustomerID", "Customer ID"])
invoice_col = find_column(
    df, ["Invoice Number", "InvoiceNo", "Invoice"]
)
quantity_col = find_column(df, ["Quantity"])
country_col = find_column(df, ["Country"])
product_col = find_column(df, ["Description", "Product"])
date_col = find_column(
    df, ["Invoice Date", "InvoiceDate", "InvoiceDateOnly"]
)

if revenue_col is None:
    st.error("Revenue column was not found.")
    st.stop()

df[revenue_col] = pd.to_numeric(
    df[revenue_col], errors="coerce"
)
df = df.dropna(subset=[revenue_col]).copy()

if date_col:
    df[date_col] = pd.to_datetime(
        df[date_col], errors="coerce"
    )

# --------------------------------------------------
# SIDEBAR NAVIGATION
# --------------------------------------------------
st.sidebar.header("Dashboard Navigation")

page = st.sidebar.radio(
    "Select Dashboard Section",
    [
        "Business Overview",
        "Customer Intelligence",
        "Sales Forecast & Insights",
        "Data Explorer"
    ]
)

st.sidebar.divider()
st.sidebar.header("Dashboard Filters")

filtered_df = df.copy()

# COUNTRY FILTER
if country_col:
    countries = sorted(
        filtered_df[country_col]
        .dropna()
        .astype(str)
        .unique()
        .tolist()
    )

    selected_countries = st.sidebar.multiselect(
        "Select Country",
        countries,
        default=countries
    )

    filtered_df = filtered_df[
        filtered_df[country_col]
        .astype(str)
        .isin(selected_countries)
    ]

# DATE FILTER
if date_col and filtered_df[date_col].notna().any():

    min_date = filtered_df[date_col].min().date()
    max_date = filtered_df[date_col].max().date()

    date_range = st.sidebar.date_input(
        "Select Date Range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date
    )

    if isinstance(date_range, (tuple, list)) and len(date_range) == 2:
        start_date, end_date = date_range

        filtered_df = filtered_df[
            filtered_df[date_col].dt.date.between(
                start_date, end_date
            )
        ]

st.sidebar.divider()
st.sidebar.caption("E-Commerce Analytics Platform")

# --------------------------------------------------
# DOWNLOAD HELPER
# --------------------------------------------------
def show_download(data, file_name, label):
    st.download_button(
        label=label,
        data=data.to_csv(index=False).encode("utf-8"),
        file_name=file_name,
        mime="text/csv"
    )


# ==================================================
# PAGE 1: BUSINESS OVERVIEW
# ==================================================
if page == "Business Overview":

    st.subheader("📊 Business Overview")

    total_revenue = filtered_df[revenue_col].sum()

    total_customers = (
        filtered_df[customer_col].nunique()
        if customer_col else 0
    )

    total_orders = (
        filtered_df[invoice_col].nunique()
        if invoice_col else 0
    )

    total_quantity = (
        pd.to_numeric(
            filtered_df[quantity_col], errors="coerce"
        ).sum()
        if quantity_col else 0
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Revenue", f"£{total_revenue:,.2f}")
    c2.metric("Total Customers", f"{total_customers:,}")
    c3.metric("Total Orders", f"{total_orders:,}")
    c4.metric("Total Quantity", f"{total_quantity:,.0f}")

    st.divider()

    # MONTHLY REVENUE TREND
    if date_col:
        st.subheader("📈 Monthly Revenue Trend")

        monthly_data = filtered_df.dropna(
            subset=[date_col]
        ).copy()

        if not monthly_data.empty:

            monthly_data["Month"] = (
                monthly_data[date_col]
                .dt.to_period("M")
                .astype(str)
            )

            monthly_revenue = (
                monthly_data.groupby("Month")[revenue_col]
                .sum()
                .reset_index()
                .sort_values("Month")
            )

            st.line_chart(
                monthly_revenue.set_index("Month")
            )

    # COUNTRY-WISE REVENUE
    if country_col:
        st.subheader("🌍 Country-wise Revenue")

        country_revenue = (
            filtered_df.groupby(country_col)[revenue_col]
            .sum()
            .sort_values(ascending=False)
            .head(10)
        )

        st.bar_chart(country_revenue)

    # TOP PRODUCTS
    if product_col:
        st.subheader("🏆 Top 10 Products by Revenue")

        product_revenue = (
            filtered_df.groupby(product_col)[revenue_col]
            .sum()
            .sort_values(ascending=False)
            .head(10)
        )

        st.bar_chart(product_revenue)

    # TOP CUSTOMERS
    if customer_col:
        st.subheader("👥 Top 10 Customers by Revenue")

        customer_revenue = (
            filtered_df.groupby(customer_col)[revenue_col]
            .sum()
            .sort_values(ascending=False)
            .head(10)
        )

        st.bar_chart(customer_revenue)

    # ADVANCED BUSINESS INSIGHTS
    st.divider()
    st.subheader("💡 Advanced Business Insights")

    average_order_value = (
        total_revenue / total_orders
        if total_orders > 0 else 0
    )

    revenue_per_customer = (
        total_revenue / total_customers
        if total_customers > 0 else 0
    )

    if customer_col and invoice_col:
        orders_per_customer = (
            filtered_df.groupby(customer_col)[invoice_col]
            .nunique()
        )
        repeat_customers = int(
            (orders_per_customer > 1).sum()
        )
    else:
        repeat_customers = 0

    i1, i2, i3 = st.columns(3)

    i1.metric(
        "Average Order Value",
        f"£{average_order_value:,.2f}"
    )

    i2.metric(
        "Revenue per Customer",
        f"£{revenue_per_customer:,.2f}"
    )

    i3.metric(
        "Repeat Customers",
        f"{repeat_customers:,}"
    )

    st.caption(
        "Repeat customers are customers with more than one "
        "distinct order in the selected sales data."
    )


# ==================================================
# PAGE 2: CUSTOMER INTELLIGENCE
# ==================================================
elif page == "Customer Intelligence":

    st.header("👥 Customer Intelligence")

    # RFM ANALYSIS
    st.subheader("Customer Segmentation - RFM Analysis")

    rfm_df = load_optional_csv(
        "customer_rfm_analysis.csv"
    )

    if rfm_df is not None:

        rfm_columns = [
            "CustomerID",
            "Recency",
            "Frequency",
            "Monetary",
            "RFM_Score",
            "Customer_Segment"
        ]

        if all(col in rfm_df.columns for col in rfm_columns):

            segment_counts = (
                rfm_df["Customer_Segment"]
                .value_counts()
                .rename_axis("Customer Segment")
                .reset_index(name="Customer Count")
            )

            st.subheader("Customer Segment Overview")

            st.bar_chart(
                segment_counts.set_index("Customer Segment")
            )

            selected_segment = st.selectbox(
                "Select Customer Segment",
                ["All Segments"] + sorted(
                    rfm_df["Customer_Segment"]
                    .dropna()
                    .unique()
                    .tolist()
                )
            )

            if selected_segment == "All Segments":
                display_rfm = rfm_df.copy()
            else:
                display_rfm = rfm_df[
                    rfm_df["Customer_Segment"]
                    == selected_segment
                ]

            st.metric(
                "Customers in Selected Segment",
                f"{len(display_rfm):,}"
            )

            st.dataframe(
                display_rfm[rfm_columns],
                use_container_width=True
            )

            show_download(
                display_rfm[rfm_columns],
                "customer_rfm_report.csv",
                "Download RFM Report"
            )

        else:
            st.error(
                "Required RFM columns are missing. "
                f"Available columns: {list(rfm_df.columns)}"
            )

    else:
        st.warning("customer_rfm_analysis.csv was not found.")

    st.divider()

    # CUSTOMER CHURN ANALYSIS
    st.subheader("📉 Customer Churn & Inactivity Analysis")

    churn_df = load_optional_csv(
        "customer_churn_analysis.csv"
    )

    if churn_df is not None:

        churn_columns = [
            "CustomerID",
            "Last_Purchase",
            "Total_Orders",
            "Total_Revenue",
            "Inactive_Days",
            "Customer_Status"
        ]

        if all(col in churn_df.columns for col in churn_columns):

            churn_df["Inactive_Days"] = pd.to_numeric(
                churn_df["Inactive_Days"],
                errors="coerce"
            )

            churn_df["Total_Revenue"] = pd.to_numeric(
                churn_df["Total_Revenue"],
                errors="coerce"
            )

            churn_df["Total_Orders"] = pd.to_numeric(
                churn_df["Total_Orders"],
                errors="coerce"
            )

            churn_df["Last_Purchase"] = pd.to_datetime(
                churn_df["Last_Purchase"],
                errors="coerce"
            )

            status_counts = (
                churn_df["Customer_Status"]
                .fillna("Unknown")
                .value_counts()
            )

            total_churn_customers = len(churn_df)

            inactive_customers = int(
                churn_df["Customer_Status"]
                .astype(str)
                .str.lower()
                .eq("inactive")
                .sum()
            )

            avg_inactive_days = churn_df[
                "Inactive_Days"
            ].mean()

            avg_inactive_days = (
                avg_inactive_days
                if pd.notna(avg_inactive_days) else 0
            )

            ch1, ch2, ch3 = st.columns(3)

            ch1.metric(
                "Customers Analyzed",
                f"{total_churn_customers:,}"
            )

            ch2.metric(
                "Inactive Customers",
                f"{inactive_customers:,}"
            )

            ch3.metric(
                "Average Inactive Days",
                f"{avg_inactive_days:,.1f}"
            )

            st.subheader("Customer Status Distribution")
            st.bar_chart(status_counts)

            selected_status = st.selectbox(
                "Filter by Customer Status",
                ["All Statuses"] + sorted(
                    churn_df["Customer_Status"]
                    .dropna()
                    .astype(str)
                    .unique()
                    .tolist()
                )
            )

            if selected_status == "All Statuses":
                display_churn = churn_df.copy()
            else:
                display_churn = churn_df[
                    churn_df["Customer_Status"].astype(str)
                    == selected_status
                ]

            st.metric(
                "Customers in Selected Status",
                f"{len(display_churn):,}"
            )

            st.dataframe(
                display_churn[churn_columns],
                use_container_width=True
            )

            show_download(
                display_churn[churn_columns],
                "customer_churn_report.csv",
                "Download Customer Churn Report"
            )

            st.caption(
                "Customer status is based on the existing analysis CSV. "
                "This is inactivity-based classification, not a "
                "prediction of future churn."
            )

        else:
            st.error(
                "Required churn columns are missing. "
                f"Available columns: {list(churn_df.columns)}"
            )

    else:
        st.warning("customer_churn_analysis.csv was not found.")


# ==================================================
# PAGE 3: SALES FORECAST & INSIGHTS
# ==================================================
elif page == "Sales Forecast & Insights":

    st.header("🔮 Sales Forecast & Business Insights")

    # SALES FORECASTING
    st.subheader("Sales Forecasting Analysis")

    forecast_df = load_optional_csv(
        "sales_forecast.csv"
    )

    if forecast_df is not None:

        required_forecast_columns = [
            "Month",
            "Forecast_Revenue"
        ]

        if all(
            col in forecast_df.columns
            for col in required_forecast_columns
        ):

            forecast_df["Forecast_Revenue"] = pd.to_numeric(
                forecast_df["Forecast_Revenue"],
                errors="coerce"
            )

            forecast_df = forecast_df.dropna(
                subset=["Forecast_Revenue"]
            ).copy()

            if not forecast_df.empty:

                st.subheader("Forecasted Revenue Trend")

                st.line_chart(
                    forecast_df.set_index("Month")[
                        "Forecast_Revenue"
                    ]
                )

                total_forecast = forecast_df[
                    "Forecast_Revenue"
                ].sum()

                average_forecast = forecast_df[
                    "Forecast_Revenue"
                ].mean()

                f1, f2 = st.columns(2)

                f1.metric(
                    "Total Forecast Revenue",
                    f"£{total_forecast:,.2f}"
                )

                f2.metric(
                    "Average Forecast Revenue",
                    f"£{average_forecast:,.2f}"
                )

                st.subheader("Forecast Data Table")

                st.dataframe(
                    forecast_df,
                    use_container_width=True
                )

                show_download(
                    forecast_df,
                    "sales_forecast_report.csv",
                    "Download Forecast CSV"
                )

            else:
                st.warning("No valid forecast values found.")

        else:
            st.error(
                "Required forecast columns are missing. "
                f"Available columns: {list(forecast_df.columns)}"
            )

    else:
        st.warning("sales_forecast.csv was not found.")

    st.divider()

    # MONTHLY REVENUE SUMMARY
    st.subheader("📅 Monthly Revenue Summary")

    summary_df = load_optional_csv(
        "monthly_revenue_summary.csv"
    )

    if summary_df is not None:

        summary_columns = ["Month", "Revenue"]

        if all(col in summary_df.columns for col in summary_columns):

            summary_df["Revenue"] = pd.to_numeric(
                summary_df["Revenue"],
                errors="coerce"
            )

            summary_df = summary_df.dropna(
                subset=["Revenue"]
            ).copy()

            summary_df["Month"] = summary_df[
                "Month"
            ].astype(str)

            if not summary_df.empty:

                summary_df["_sort_date"] = pd.to_datetime(
                    summary_df["Month"],
                    errors="coerce"
                )

                if summary_df["_sort_date"].notna().all():
                    summary_df = summary_df.sort_values(
                        "_sort_date"
                    )

                st.subheader("Monthly Revenue Chart")

                st.bar_chart(
                    summary_df.set_index("Month")["Revenue"]
                )

                best_month = summary_df.loc[
                    summary_df["Revenue"].idxmax()
                ]

                m1, m2 = st.columns(2)

                m1.metric(
                    "Total Revenue in Summary",
                    f"£{summary_df['Revenue'].sum():,.2f}"
                )

                m2.metric(
                    "Highest Revenue Month",
                    str(best_month["Month"])
                )

                st.dataframe(
                    summary_df[summary_columns],
                    use_container_width=True
                )

                show_download(
                    summary_df[summary_columns],
                    "monthly_revenue_summary_report.csv",
                    "Download Monthly Revenue Summary"
                )

            else:
                st.info("No valid monthly revenue data found.")

        else:
            st.error(
                "Required monthly summary columns are missing. "
                f"Available columns: {list(summary_df.columns)}"
            )

    else:
        st.warning("monthly_revenue_summary.csv was not found.")

    st.info(
        "Forecast values are estimates based on the existing "
        "forecasting output and are not guaranteed future sales."
    )


# ==================================================
# PAGE 4: DATA EXPLORER
# ==================================================
elif page == "Data Explorer":

    st.header("📋 Data Explorer")

    st.caption(
        "Explore and download your filtered sales dataset."
    )

    d1, d2 = st.columns(2)

    d1.metric(
        "Rows in Current View",
        f"{len(filtered_df):,}"
    )

    d2.metric(
        "Columns in Dataset",
        f"{len(filtered_df.columns):,}"
    )

    st.subheader("Dataset Preview")

    preview_rows = st.slider(
        "Number of rows to display",
        min_value=10,
        max_value=500,
        value=100,
        step=10
    )

    st.dataframe(
        filtered_df.head(preview_rows),
        use_container_width=True
    )

    show_download(
        filtered_df,
        "filtered_sales_data.csv",
        "Download Filtered Sales Data"
    )

    st.divider()

    st.subheader("Dataset Information")

    info_df = pd.DataFrame({
        "Column Name": filtered_df.columns,
        "Data Type": [
            str(dtype) for dtype in filtered_df.dtypes
        ],
        "Missing Values": [
            int(filtered_df[col].isna().sum())
            for col in filtered_df.columns
        ]
    })

    st.dataframe(
        info_df,
        use_container_width=True
    )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------
st.divider()

st.caption(
    "E-Commerce Sales & Customer Analytics Intelligence Platform"
)

st.caption(
    "Built with Python, Pandas and Streamlit"
)
