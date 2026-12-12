
-- =====================================================
-- PROJECT 1: E-COMMERCE SALES & CUSTOMER ANALYTICS
-- ADVANCED SQL ANALYSIS
-- Database: ecommerce_analytics
-- Table: clean_sales_final
-- =====================================================

USE ecommerce_analytics;


-- 1. REPEAT CUSTOMER ANALYSIS

SELECT
    CustomerID,
    COUNT(DISTINCT InvoiceNo) AS Total_Orders,
    ROUND(SUM(Revenue), 2) AS Total_Revenue,
    CASE
        WHEN COUNT(DISTINCT InvoiceNo) > 1
        THEN 'Repeat Customer'
        ELSE 'One-Time Customer'
    END AS Customer_Type
FROM clean_sales_final
WHERE CustomerID IS NOT NULL
GROUP BY CustomerID
ORDER BY Total_Orders DESC;


-- 2. CUSTOMER AVERAGE ORDER VALUE

SELECT
    CustomerID,
    COUNT(DISTINCT InvoiceNo) AS Total_Orders,
    ROUND(SUM(Revenue), 2) AS Total_Revenue,
    ROUND(
        SUM(Revenue) / COUNT(DISTINCT InvoiceNo), 2
    ) AS Average_Order_Value
FROM clean_sales_final
WHERE CustomerID IS NOT NULL
GROUP BY CustomerID
ORDER BY Total_Revenue DESC;


-- 3. CUSTOMER RETENTION ANALYSIS

SELECT
    COUNT(DISTINCT CustomerID) AS Total_Customers,
    COUNT(DISTINCT CASE
        WHEN Total_Orders > 1 THEN CustomerID
    END) AS Repeat_Customers,
    ROUND(
        COUNT(DISTINCT CASE
            WHEN Total_Orders > 1 THEN CustomerID
        END) * 100.0 / COUNT(DISTINCT CustomerID), 2
    ) AS Retention_Rate_Percentage
FROM (
    SELECT
        CustomerID,
        COUNT(DISTINCT InvoiceNo) AS Total_Orders
    FROM clean_sales_final
    WHERE CustomerID IS NOT NULL
    GROUP BY CustomerID
) AS Customer_Orders;


-- 4. MONTHLY REVENUE ANALYSIS

SELECT
    Month,
    ROUND(SUM(Revenue), 2) AS Monthly_Revenue
FROM clean_sales_final
GROUP BY Month
ORDER BY Month;


-- 5. PRODUCT PERFORMANCE ANALYSIS - TOP 10

SELECT
    StockCode,
    Description,
    SUM(Quantity) AS Total_Quantity_Sold,
    ROUND(SUM(Revenue), 2) AS Total_Revenue
FROM clean_sales_final
GROUP BY StockCode, Description
ORDER BY Total_Revenue DESC
LIMIT 10;


-- 6. COUNTRY-WISE SALES PERFORMANCE

SELECT
    Country,
    COUNT(DISTINCT InvoiceNo) AS Total_Orders,
    COUNT(DISTINCT CustomerID) AS Total_Customers,
    SUM(Quantity) AS Total_Quantity_Sold,
    ROUND(SUM(Revenue), 2) AS Total_Revenue
FROM clean_sales_final
GROUP BY Country
ORDER BY Total_Revenue DESC;


-- 7. MONTH-OVER-MONTH REVENUE GROWTH

SELECT
    Month,
    Monthly_Revenue,
    Previous_Month_Revenue,
    ROUND(
        (Monthly_Revenue - Previous_Month_Revenue)
        / NULLIF(Previous_Month_Revenue, 0) * 100,
        2
    ) AS MoM_Growth_Percentage
FROM (
    SELECT
        Month,
        Monthly_Revenue,
        LAG(Monthly_Revenue) OVER (ORDER BY Month)
            AS Previous_Month_Revenue
    FROM (
        SELECT
            Month,
            ROUND(SUM(Revenue), 2) AS Monthly_Revenue
        FROM clean_sales_final
        GROUP BY Month
    ) AS Monthly_Sales
) AS Revenue_Comparison
ORDER BY Month;


-- 8. CUSTOMER PURCHASE FREQUENCY

SELECT
    CustomerID,
    COUNT(DISTINCT InvoiceNo) AS Total_Orders,
    ROUND(
        COUNT(DISTINCT InvoiceNo) / 12.0, 2
    ) AS Average_Monthly_Order_Frequency,
    ROUND(SUM(Revenue), 2) AS Total_Revenue
FROM clean_sales_final
WHERE CustomerID IS NOT NULL
GROUP BY CustomerID
ORDER BY Total_Orders DESC;


-- 9. COUNTRY-WISE AVERAGE ORDER VALUE

SELECT
    Country,
    COUNT(DISTINCT InvoiceNo) AS Total_Orders,
    ROUND(SUM(Revenue), 2) AS Total_Revenue,
    ROUND(
        SUM(Revenue) / NULLIF(COUNT(DISTINCT InvoiceNo), 0),
        2
    ) AS Average_Order_Value
FROM clean_sales_final
GROUP BY Country
ORDER BY Average_Order_Value DESC;


-- 10. TOP 10 CUSTOMERS BY REVENUE

SELECT
    CustomerID,
    COUNT(DISTINCT InvoiceNo) AS Total_Orders,
    ROUND(SUM(Revenue), 2) AS Total_Revenue
FROM clean_sales_final
WHERE CustomerID IS NOT NULL
GROUP BY CustomerID
ORDER BY Total_Revenue DESC
LIMIT 10;


-- 11. DAY-WISE SALES PERFORMANCE

SELECT
    DAYNAME(InvoiceDate) AS Day_Name,
    COUNT(DISTINCT InvoiceNo) AS Total_Orders,
    SUM(Quantity) AS Total_Quantity_Sold,
    ROUND(SUM(Revenue), 2) AS Total_Revenue
FROM clean_sales_final
GROUP BY DAYOFWEEK(InvoiceDate), DAYNAME(InvoiceDate)
ORDER BY DAYOFWEEK(InvoiceDate);


-- 12. ORDER VALUE ANALYSIS

WITH Invoice_Sales AS (
    SELECT
        InvoiceNo,
        ROUND(SUM(Revenue), 2) AS Invoice_Value
    FROM clean_sales_final
    GROUP BY InvoiceNo
)
SELECT
    COUNT(*) AS Total_Invoices,
    ROUND(AVG(Invoice_Value), 2) AS Average_Order_Value,
    ROUND(MAX(Invoice_Value), 2) AS Highest_Order_Value,
    ROUND(MIN(Invoice_Value), 2) AS Lowest_Order_Value
FROM Invoice_Sales;


-- 13. COUNTRY-WISE REVENUE CONTRIBUTION

WITH Country_Sales AS (
    SELECT
        Country,
        ROUND(SUM(Revenue), 2) AS Country_Revenue
    FROM clean_sales_final
    GROUP BY Country
)
SELECT
    Country,
    Country_Revenue,
    ROUND(
        Country_Revenue * 100.0 /
        SUM(Country_Revenue) OVER (),
        2
    ) AS Revenue_Contribution_Percentage
FROM Country_Sales
ORDER BY Country_Revenue DESC;


-- 14. QUARTER-WISE SALES PERFORMANCE

SELECT
    YEAR(InvoiceDate) AS Sales_Year,
    QUARTER(InvoiceDate) AS Sales_Quarter,
    COUNT(DISTINCT InvoiceNo) AS Total_Orders,
    SUM(Quantity) AS Total_Quantity_Sold,
    ROUND(SUM(Revenue), 2) AS Total_Revenue
FROM clean_sales_final
GROUP BY
    YEAR(InvoiceDate),
    QUARTER(InvoiceDate)
ORDER BY
    Sales_Year,
    Sales_Quarter;


-- =====================================================
-- END OF ADVANCED SQL ANALYSIS
-- =====================================================
