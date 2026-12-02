CREATE DATABASE demand_forecasting_final;

USE demand_forecasting_final;

SELECT COUNT(*) AS total_records
FROM demand_forecasting_final;

SELECT
    COUNT(*) AS total_records,
    SUM(Units_Sold) AS total_units_sold,
    ROUND(AVG(Units_Sold), 2) AS avg_demand,
    COUNT(DISTINCT Product_ID) AS total_products,
    COUNT(DISTINCT Store_ID) AS total_stores,
    SUM(Inventory_Level) AS total_inventory,
    SUM(Units_Ordered) AS total_units_ordered
FROM demand_forecasting_final;

SELECT
    MONTH(Date) AS month_no,
    MONTHNAME(Date) AS month_name,
    SUM(Units_Sold) AS total_demand
FROM demand_forecasting_final
GROUP BY MONTH(Date), MONTHNAME(Date)
ORDER BY month_no;

SELECT
    Category,
    SUM(Units_Sold) AS total_demand,
    ROUND(AVG(Unit_Price), 2) AS avg_price,
    SUM(Inventory_Level) AS total_inventory
FROM demand_forecasting_final
GROUP BY Category
ORDER BY total_demand DESC;

SELECT
    Product_Name,
    Category,
    SUM(Units_Sold) AS total_units_sold
FROM demand_forecasting_final
GROUP BY Product_Name, Category
ORDER BY total_units_sold DESC
LIMIT 10;

SELECT
    Store_City,
    SUM(Units_Sold) AS total_demand,
    SUM(Inventory_Level) AS total_inventory,
    SUM(Units_Ordered) AS total_orders,
    ROUND(AVG(Units_Sold), 2) AS avg_demand
FROM demand_forecasting_final
GROUP BY Store_City
ORDER BY total_demand DESC;

SELECT
    Stock_Status,
    COUNT(*) AS total_records,
    SUM(Units_Sold) AS total_demand,
    SUM(Inventory_Level) AS total_inventory
FROM (
    SELECT
        CASE
            WHEN Inventory_Level < Reorder_Point THEN 'Low Stock'
            WHEN Inventory_Level > Units_Sold * 3 THEN 'Overstock'
            ELSE 'Optimal Stock'
        END AS Stock_Status,
        Units_Sold,
        Inventory_Level
    FROM demand_forecasting_final
) AS inventory_analysis
GROUP BY Stock_Status
ORDER BY total_records DESC;

SELECT
    Store_City,
    Category,
    COUNT(*) AS reorder_records,
    SUM(Units_Sold) AS total_demand,
    SUM(Units_Ordered) AS total_ordered
FROM demand_forecasting_final
WHERE Inventory_Level < Reorder_Point
GROUP BY Store_City, Category
ORDER BY reorder_records DESC;

SELECT
    Supplier_ID,
    COUNT(*) AS total_records,
    SUM(Units_Sold) AS total_demand,
    SUM(Units_Ordered) AS total_units_ordered,
    ROUND(AVG(Lead_Time_Days), 2) AS avg_lead_time
FROM demand_forecasting_final
GROUP BY Supplier_ID
ORDER BY total_demand DESC;

SELECT
    Product_Name,
    Category,
    SUM(Units_Sold) AS total_demand,
    SUM(Inventory_Level) AS total_inventory,
    SUM(Units_Ordered) AS total_ordered,
    ROUND(AVG(Reorder_Point), 2) AS avg_reorder_point
FROM demand_forecasting_final
GROUP BY Product_Name, Category
ORDER BY total_demand DESC;