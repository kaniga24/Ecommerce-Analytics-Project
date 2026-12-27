-- Create E-Commerce Analytics Database
CREATE DATABASE IF NOT EXISTS ecommerce_analytics;

-- Select Database
USE ecommerce_analytics;

-- Create Retail Transactions Table
CREATE TABLE IF NOT EXISTS retail_transactions (
    InvoiceNo VARCHAR(20),
    StockCode VARCHAR(20),
    Description TEXT,
    Quantity INT,
    InvoiceDate DATETIME,
    UnitPrice DECIMAL(10,2),
    CustomerID INT,
    Country VARCHAR(100),
    Revenue DECIMAL(12,2)
);