-- QUERY 1: Total Business Revenue
SELECT
    ROUND(SUM(Revenue), 2) AS Total_Revenue
FROM retail_sales;


-- QUERY 2: Monthly Revenue
SELECT
    strftime('%Y-%m', InvoiceDate) AS Month,
    ROUND(SUM(Revenue), 2) AS Monthly_Revenue
FROM retail_sales
GROUP BY Month
ORDER BY Monthly_Revenue DESC;


-- QUERY 3: Top 10 Products
SELECT
    Description,
    SUM(Quantity) AS Units_Sold,
    ROUND(SUM(Revenue), 2) AS Total_Revenue
FROM retail_sales
WHERE Description != 'Manual'
AND Description NOT LIKE '%POSTAGE%'
GROUP BY Description
ORDER BY Total_Revenue DESC
LIMIT 10;


-- QUERY 4: Top 10 Customers
SELECT
    "Customer ID",
    COUNT(DISTINCT Invoice) AS Total_Orders,
    ROUND(SUM(Revenue), 2) AS Total_Revenue
FROM retail_sales
WHERE "Customer ID" IS NOT NULL
GROUP BY "Customer ID"
ORDER BY Total_Revenue DESC
LIMIT 10;


-- QUERY 5: Country-wise Revenue
SELECT
    Country,
    COUNT(DISTINCT Invoice) AS Total_Orders,
    ROUND(SUM(Revenue), 2) AS Total_Revenue
FROM retail_sales
GROUP BY Country
ORDER BY Total_Revenue DESC;

--QUERY 6
SELECT COUNT(DISTINCT "Customer ID") AS Total_Customers
FROM retail_sales
WHERE "Customer ID" IS NOT NULL;