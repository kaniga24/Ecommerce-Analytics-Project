
USE ecommerce_analytics;

-- 1. Total Revenue
SELECT ROUND(SUM(Revenue), 2) AS Total_Revenue
FROM retail_transactions;

-- 2. Total Orders
SELECT COUNT(DISTINCT InvoiceNo) AS Total_Orders
FROM retail_transactions;

-- 3. Total Customers
SELECT COUNT(DISTINCT CustomerID) AS Total_Customers
FROM retail_transactions;

-- 4. Total Products Sold
SELECT SUM(Quantity) AS Total_Products_Sold
FROM retail_transactions;

-- 5. Top 10 Products
SELECT Description,
       ROUND(SUM(Revenue), 2) AS Total_Revenue
FROM retail_transactions
GROUP BY Description
ORDER BY Total_Revenue DESC
LIMIT 10;

-- 6. Country-wise Revenue
SELECT Country,
       ROUND(SUM(Revenue), 2) AS Total_Revenue
FROM retail_transactions
GROUP BY Country
ORDER BY Total_Revenue DESC;

-- 7. Monthly Revenue
SELECT DATE_FORMAT(InvoiceDate, '%Y-%m') AS Month,
       ROUND(SUM(Revenue), 2) AS Monthly_Revenue
FROM retail_transactions
GROUP BY Month
ORDER BY Month;
