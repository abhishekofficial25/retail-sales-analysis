-- Retail Sales Analysis: SQL practice queries
-- Import retail_sales.csv into a table named retail_sales.

-- 1. Total revenue, orders and units sold
SELECT
    SUM(Revenue_INR) AS total_revenue,
    COUNT(DISTINCT Order_ID) AS total_orders,
    SUM(Quantity) AS units_sold
FROM retail_sales;

-- 2. Revenue by category
SELECT Category, ROUND(SUM(Revenue_INR), 2) AS revenue
FROM retail_sales
GROUP BY Category
ORDER BY revenue DESC;

-- 3. Revenue by region
SELECT Region, ROUND(SUM(Revenue_INR), 2) AS revenue
FROM retail_sales
GROUP BY Region
ORDER BY revenue DESC;

-- 4. Online vs store sales
SELECT Sales_Channel, ROUND(SUM(Revenue_INR), 2) AS revenue
FROM retail_sales
GROUP BY Sales_Channel
ORDER BY revenue DESC;

-- 5. Monthly revenue (syntax shown for MySQL)
SELECT DATE_FORMAT(STR_TO_DATE(Order_Date, '%Y-%m-%d'), '%Y-%m') AS sales_month,
       ROUND(SUM(Revenue_INR), 2) AS revenue
FROM retail_sales
GROUP BY sales_month
ORDER BY sales_month;

-- 6. Top 5 products by revenue
SELECT Product, ROUND(SUM(Revenue_INR), 2) AS revenue
FROM retail_sales
GROUP BY Product
ORDER BY revenue DESC
LIMIT 5;
