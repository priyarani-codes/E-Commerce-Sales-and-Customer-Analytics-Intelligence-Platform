# E-Commerce Sales & Customer Analytics Intelligence Platform

## Project Overview

The E-Commerce Sales & Customer Analytics Intelligence Platform is a data analytics and business intelligence project designed to analyze online retail sales, customer purchasing behavior, product performance, and revenue trends.

The project uses Python, SQL, Power BI, and Streamlit to transform raw retail data into meaningful business insights.

## Project Objectives

- Analyze overall sales and revenue performance.
- Identify top-performing products and countries.
- Understand customer purchasing behavior.
- Analyze repeat customers and customer retention.
- Study monthly and quarterly revenue trends.
- Forecast future sales trends.
- Explore customer segmentation and inactivity patterns.

## Technologies Used

| Technology           | Purpose                                     |
| -------------------- | ------------------------------------------- |
| Python               | Data cleaning, analysis and visualization   |
| Pandas & NumPy       | Data manipulation                           |
| Matplotlib & Seaborn | Data visualization                          |
| MySQL                | Database management and SQL analysis        |
| Power BI             | Interactive business intelligence dashboard |
| Streamlit            | Interactive web dashboard                   |
| Git & GitHub         | Version control and project hosting         |

## Project Structure

```text
E-Commerce-Sales-and-Customer-Analytics-Intelligence-Platform/
│
├── data/
├── python/
├── sql/
│   ├── ecommerce_analysis.sql
│   └── advanced_sql_analysis.sql
├── powerbi/
├── reports/
├── app.py
└── README.md
```

## Key Analysis

### Python Analysis

- Exploratory Data Analysis (EDA)
- Customer Segmentation using RFM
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

## How to Run the Project

### 1. Install Dependencies

Open the project folder in VS Code and run:

```bash
pip install pandas numpy matplotlib seaborn openpyxl streamlit
```

### 2. Run Python Scripts

Open the VS Code terminal and execute scripts from the project root:

```bash
python python/check_csv_rows.py
python python/data_analysis.py
python python/eda.py
python python/customer_segmentation.py
python python/customer_segmentation_visualization.py
python python/sales_forecasting.py
python python/customer_churn_analysis.py
python python/advanced_sales_visualization.py
```

### 3. Run Streamlit Dashboard

```bash
python -m streamlit run app.py
```

### 4. Run SQL Analysis

1. Open MySQL Workbench.
2. Connect to your MySQL database.
3. Execute the SQL scripts from the `sql` folder.
4. Select and execute individual queries to view their results.

Database: `ecommerce_analytics`

Main table: `clean_sales_final`

### 5. Open Power BI Dashboard

Open the `.pbix` dashboard file from the `powerbi` folder using Power BI Desktop.

## Dataset

Source: UCI Online Retail Dataset.

The project uses cleaned online retail transaction data for sales and customer analytics.

## Important Notes

- Sales forecasts are estimates based on historical trends, not guaranteed future results.
- Customer inactivity analysis uses purchase inactivity to classify customer status; it is not a predictive AI churn model.
- MySQL database connection and dataset paths must be configured correctly before running the related scripts.

## Project Status

Core Python analysis, SQL analysis, Power BI dashboard, and Streamlit dashboard have been developed. Final documentation and end-to-end verification are in progress.

## Author

BCA Student | Aspiring Data Analyst & Software Developer
