-- =====================================================
-- PROJECT: E-Commerce Sales & Customer Analytics
-- SQL ANALYSIS
-- Database: ecommerce_analytics
-- Table: clean_sales_final
-- =====================================================

USE ecommerce_analytics;


-- QUERY 1: Connection Test
SELECT 1;


-- QUERY 2: Total Records
SELECT
    COUNT(*) AS total_records
FROM clean_sales_final;


-- QUERY 3: Total Revenue
SELECT
    ROUND(SUM(Revenue), 2) AS total_revenue
FROM clean_sales_final;


-- QUERY 4: Average Revenue
SELECT
    ROUND(AVG(Revenue), 2) AS average_revenue
FROM clean_sales_final;


-- QUERY 5: Total Unique Customers
SELECT
    COUNT(DISTINCT CustomerID) AS unique_customers
FROM clean_sales_final;


-- QUERY 6: Total Countries
SELECT
    COUNT(DISTINCT Country) AS total_countries
FROM clean_sales_final;


-- QUERY 7: Total Quantity Sold
SELECT
    SUM(Quantity) AS total_quantity_sold
FROM clean_sales_final;


-- QUERY 8: Date Range
SELECT
    MIN(InvoiceDate) AS first_order_date,
    MAX(InvoiceDate) AS last_order_date
FROM clean_sales_final;


-- QUERY 9: Top 10 Countries by Revenue
SELECT
    Country,
    ROUND(SUM(Revenue), 2) AS total_revenue
FROM clean_sales_final
GROUP BY Country
ORDER BY total_revenue DESC
LIMIT 10;


-- QUERY 10: Monthly Revenue
SELECT
    Month,
    ROUND(SUM(Revenue), 2) AS monthly_revenue
FROM clean_sales_final
GROUP BY Month
ORDER BY Month;


-- QUERY 11: Top 10 Products by Revenue
SELECT
    StockCode,
    Description,
    SUM(Quantity) AS total_quantity,
    ROUND(SUM(Revenue), 2) AS total_revenue
FROM clean_sales_final
GROUP BY StockCode, Description
ORDER BY total_revenue DESC
LIMIT 10;


-- QUERY 12: Top 10 Customers by Revenue
SELECT
    CustomerID,
    ROUND(SUM(Revenue), 2) AS total_revenue
FROM clean_sales_final
WHERE CustomerID IS NOT NULL
GROUP BY CustomerID
ORDER BY total_revenue DESC
LIMIT 10;


-- QUERY 13: Sales by Country (Quantity)
SELECT
    Country,
    SUM(Quantity) AS total_quantity
FROM clean_sales_final
GROUP BY Country
ORDER BY total_quantity DESC;


-- QUERY 14: Monthly Sales Quantity
SELECT
    Month,
    SUM(Quantity) AS monthly_quantity
FROM clean_sales_final
GROUP BY Month
ORDER BY Month;


-- QUERY 15: Top 10 Products by Quantity
SELECT
    StockCode,
    Description,
    SUM(Quantity) AS total_quantity
FROM clean_sales_final
GROUP BY StockCode, Description
ORDER BY total_quantity DESC
LIMIT 10;


-- QUERY 16: Customer Purchase Frequency
SELECT
    CustomerID,
    COUNT(DISTINCT InvoiceNo) AS total_orders
FROM clean_sales_final
WHERE CustomerID IS NOT NULL
GROUP BY CustomerID
ORDER BY total_orders DESC
LIMIT 10;


-- QUERY 17: Cancelled Orders Analysis
SELECT
    COUNT(*) AS cancelled_transactions,
    ROUND(SUM(Revenue), 2) AS cancelled_revenue
FROM clean_sales_final
WHERE InvoiceNo LIKE 'C%';

-- =====================================================
-- END OF SQL ANALYSIS
-- =====================================================
