-- Database Verification Queries and Results for swiggy_capstone.db
-- Verification Run Results:
-- 1. Table Counts:
--    restaurants: 15
--    customers: 50
--    orders: 420
--    cuisine_targets: 6
--
-- 2. Orders Status Distribution:
--    Delivered: 358
--    Cancelled: 35
--    Pending: 27

-- Query 1: Verify total row counts across all four core tables
SELECT 'restaurants' AS table_name, COUNT(*) AS total_count FROM restaurants
UNION ALL
SELECT 'customers' AS table_name, COUNT(*) AS total_count FROM customers
UNION ALL
SELECT 'UNION orders' AS table_name, COUNT(*) AS total_count FROM orders
UNION ALL
SELECT 'cuisine_targets' AS table_name, COUNT(*) AS total_count FROM cuisine_targets;

-- Query 2: Verify distribution of order statuses
SELECT status, COUNT(*) AS order_count
FROM orders
GROUP BY status;
