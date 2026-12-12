# E-Commerce Sales & Customer Analytics Intelligence Platform

### An End-to-End Data Analytics and Business Intelligence Project

A comprehensive data analytics platform designed to analyze online retail sales, customer purchasing behavior, product performance, and business trends using Python, SQL, MySQL, Power BI, and Streamlit.

---

## 1. Project Overview

The E-Commerce Sales & Customer Analytics Intelligence Platform transforms raw online retail transaction data into meaningful business insights.

It combines data cleaning, exploratory data analysis, customer segmentation, SQL analytics, sales forecasting, and interactive dashboards to support data-driven business decisions.

## 2. Project Objectives

- Analyze overall sales and revenue performance.
- Identify top-performing products and countries.
- Understand customer purchasing behavior.
- Analyze repeat customers and customer retention.
- Study monthly and quarterly revenue trends.
- Estimate future sales trends using historical data.
- Explore customer segmentation and purchase inactivity patterns.

## 3. Technologies Used

| Technology           | Purpose                                     |
| -------------------- | ------------------------------------------- |
| Python               | Data cleaning, analysis and visualization   |
| Pandas & NumPy       | Data manipulation                           |
| Matplotlib & Seaborn | Data visualization                          |
| MySQL                | Database management and SQL analysis        |
| Power BI             | Interactive business intelligence dashboard |
| Streamlit            | Interactive web dashboard                   |
| Git & GitHub         | Version control and project hosting         |

## 4. Project Structure

```text
E-Commerce-Sales-and-Customer-Analytics-Intelligence-Platform/
│
├── data/
│   ├── Online Retail.xlsx
│   ├── clean_sales_data.csv
│   ├── customer_churn_analysis.csv
│   ├── customer_rfm_analysis.csv
│   ├── monthly_revenue_summary.csv
│   └── sales_forecast.csv
│
├── python/
│   ├── advanced_sales_visualization.py
│   ├── check_csv_rows.py
│   ├── customer_churn_analysis.py
│   ├── customer_segmentation.py
│   ├── customer_segmentation_visualization.py
│   ├── data_analysis.py
│   └── sales_forecasting.py
│
├── sql/
│   ├── ecommerce_analysis.sql
│   └── advanced_sql_analysis.sql
│
├── powerbi/
│   └── ecommerce_sales_dashboard.pbix
│
├── reports/
│   └── E-Commerce_Project_Documentation.docx
│
├── app.py
└── README.md
```

## 5. Key Project Modules

### Python Analysis

- Exploratory Data Analysis (EDA)
- Customer Segmentation using RFM analysis
- Sales Forecasting
- Customer Churn and Inactivity Analysis
- Advanced Sales Visualization

### SQL Analysis

- Repeat Customer Analysis
- Customer Retention Analysis
- Monthly Revenue Analysis
- Product Performance Analysis
- Country-wise Sales Performance
- Month-over-Month Revenue Growth
- Customer Purchase Frequency
- Average Order Value
- Top 10 Customers by Revenue
- Day-wise Sales Performance
- Order Value Analysis
- Revenue Contribution Analysis
- Quarterly Sales Performance

### Power BI Dashboard

- Revenue and customer KPIs
- Monthly revenue trends
- Country-wise sales analysis
- Top products and customers
- Interactive filters and dashboard navigation

### Streamlit Dashboard

- Business Overview
- Customer Intelligence
- Sales Forecast & Insights
- Data Explorer
- Interactive data filtering and CSV downloads

## 6. Installation and Setup

Open the project root folder in VS Code and open its integrated terminal.

### Step 1: Install Dependencies

```bash
pip install pandas numpy matplotlib seaborn openpyxl streamlit
```

### Step 2: Run Python Scripts

Execute commands from the project root directory.

| Task                         | Command                                                |
| ---------------------------- | ------------------------------------------------------ |
| Check CSV rows               | `python python/check_csv_rows.py`                      |
| Data analysis                | `python python/data_analysis.py`                       |
| Customer segmentation        | `python python/customer_segmentation.py`               |
| RFM visualization            | `python python/customer_segmentation_visualization.py` |
| Sales forecasting            | `python python/sales_forecasting.py`                   |
| Customer inactivity analysis | `python python/customer_churn_analysis.py`             |
| Advanced sales visualization | `python python/advanced_sales_visualization.py`        |

### Step 3: Run Streamlit Dashboard

```bash
python -m streamlit run app.py
```

### Step 4: Run SQL Analysis

1. Open MySQL Workbench.
2. Connect to your MySQL server.
3. Select the `ecommerce_analytics` database.
4. Open SQL files from the `sql` folder.
5. Execute individual queries to view analysis results.

**Database:** `ecommerce_analytics`

**Main Table:** `clean_sales_final`

SQL files:

- `sql/ecommerce_analysis.sql`
- `sql/advanced_sql_analysis.sql`

### Step 5: Open Power BI Dashboard

Open the following file using Power BI Desktop:

`powerbi/ecommerce_sales_dashboard.pbix`

## 7. Dataset

**Source:** UCI Online Retail Dataset.

The project uses online retail transaction data and a cleaned dataset for sales and customer analytics.

## 8. Important Notes

- Sales forecasts are estimates based on historical trends and are not guaranteed future results.
- Customer inactivity analysis classifies customers based on purchase inactivity; it is not a predictive AI churn model.
- Database connections, dataset paths, and required Python packages must be configured correctly before running scripts.
- Some Python scripts generate or update CSV files and visualizations in the `data` folder.

## 9. Project Status

Core Python analysis, SQL analysis, Power BI dashboard, and Streamlit dashboard have been developed.

## 10. Author

BCA Student | Aspiring Data Analyst & Software Developer
