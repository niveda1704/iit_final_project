-- ============================================================================
-- 02_aggregation_joins.sql: Aggregation, Joins, and HAVING Queries
-- ============================================================================

-- (a) INNER JOIN of orders to restaurants, GROUP BY cuisine
-- Calculates order count, total revenue, and average order value for Delivered orders only.
-- Filters for cuisines with total revenue exceeding 40,000 INR using HAVING.
SELECT 
    r.cuisine,
    COUNT(o.order_id) AS order_count,
    SUM(o.amount_inr) AS total_revenue,
    AVG(o.amount_inr) AS avg_revenue
FROM orders o
INNER JOIN restaurants r ON o.restaurant_id = r.restaurant_id
WHERE o.status = 'Delivered'
GROUP BY r.cuisine
HAVING total_revenue > 40000
ORDER BY total_revenue DESC;

-- (b) LEFT JOIN of restaurants to orders, GROUP BY restaurant
-- Counts total orders per restaurant across ALL order statuses (Delivered, Cancelled, Pending).
-- Uses LEFT JOIN so that restaurants with 0 matching orders are preserved with a count of 0.
-- Ordered ascending by total_orders to surface the least-active restaurants.
SELECT 
    r.restaurant_id,
    r.name AS restaurant_name,
    r.cuisine,
    r.city,
    COUNT(o.order_id) AS total_orders
FROM restaurants r
LEFT JOIN orders o ON r.restaurant_id = o.restaurant_id
GROUP BY r.restaurant_id, r.name, r.cuisine, r.city
ORDER BY total_orders ASC, r.restaurant_id ASC;
