-- 1. Total revenue
SELECT ROUND(SUM(Purchase_Amount), 2) AS total_revenue FROM sales;

-- 2. Total spend and order frequency per customer
SELECT Customer_ID,
       ROUND(SUM(Purchase_Amount), 2) AS total_spend,
       COUNT(DISTINCT Transaction_ID) AS purchase_frequency
FROM sales
GROUP BY Customer_ID
ORDER BY total_spend DESC;

-- 3. Top 5 cities by revenue
SELECT City, ROUND(SUM(Purchase_Amount), 2) AS revenue
FROM sales
GROUP BY City
ORDER BY revenue DESC
LIMIT 5;

-- 4. Best-performing product categories
SELECT Category,
       ROUND(SUM(Purchase_Amount), 2) AS category_revenue,
       ROUND(100.0 * SUM(Purchase_Amount) / (SELECT SUM(Purchase_Amount) FROM sales), 2) AS contribution_pct
FROM sales
GROUP BY Category
ORDER BY category_revenue DESC;

-- 5. Repeat purchase rate
WITH customer_orders AS (
    SELECT Customer_ID, COUNT(DISTINCT Transaction_ID) AS order_count
    FROM sales GROUP BY Customer_ID
)
SELECT ROUND(
    100.0 * SUM(CASE WHEN order_count > 1 THEN 1 ELSE 0 END) / COUNT(*), 2
) AS repeat_purchase_rate_pct
FROM customer_orders;

-- 6. Average order value
SELECT ROUND(SUM(Purchase_Amount) / COUNT(DISTINCT Transaction_ID), 2) AS average_order_value
FROM sales;

-- 7. Monthly revenue trend (SQLite)
SELECT strftime('%Y-%m', Purchase_Date) AS month,
       ROUND(SUM(Purchase_Amount), 2) AS revenue
FROM sales
GROUP BY month
ORDER BY month;

-- 8. Top products by units sold
SELECT Product, SUM(Quantity) AS units_sold,
       ROUND(SUM(Purchase_Amount), 2) AS revenue
FROM sales
GROUP BY Product
ORDER BY units_sold DESC
LIMIT 10;
