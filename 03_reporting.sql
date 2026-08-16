-- ============================================================================
-- 03_reporting.sql: CASE WHEN Tiering, Monthly Business Report & Target Variance
-- ============================================================================

-- (a) Restaurant Revenue Tiering Query
-- Tiers every restaurant by its total Delivered revenue using a three-tier CASE WHEN classification:
-- 'High' (>= 50,000 INR), 'Medium' (>= 20,000 INR), 'Low' (< 20,000 INR).
SELECT 
    r.restaurant_id,
    r.name AS restaurant_name,
    r.cuisine,
    r.city,
    COALESCE(SUM(o.amount_inr), 0) AS total_revenue,
    CASE 
        WHEN COALESCE(SUM(o.amount_inr), 0) >= 50000 THEN 'High'
        WHEN COALESCE(SUM(o.amount_inr), 0) >= 20000 THEN 'Medium'
        ELSE 'Low'
    END AS revenue_tier
FROM restaurants r
LEFT JOIN orders o ON r.restaurant_id = o.restaurant_id AND o.status = 'Delivered'
GROUP BY r.restaurant_id, r.name, r.cuisine, r.city
ORDER BY total_revenue DESC;


-- (b) Monthly Business Report by Cuisine
-- Computes cuisine, month (YYYY-MM via strftime), order_count, total_revenue, and avg_revenue
-- considering Delivered orders only. Grouped by cuisine and month, ordered by cuisine then month.
SELECT 
    r.cuisine,
    strftime('%Y-%m', o.order_date) AS month,
    COUNT(o.order_id) AS order_count,
    SUM(o.amount_inr) AS total_revenue,
    AVG(o.amount_inr) AS avg_revenue
FROM orders o
JOIN restaurants r ON o.restaurant_id = r.restaurant_id
WHERE o.status = 'Delivered'
GROUP BY r.cuisine, month
ORDER BY r.cuisine, month;


-- (c) Target Variance and Performance Tagging Query
-- Joins cuisine-level total revenue to cuisine_targets table.
-- Computes variance = (target_revenue_inr - total_revenue) and percentage_variance.
-- Uses floating point math ((total_revenue - target_revenue_inr) * 100.0) / target_revenue_inr.
-- Tags cuisines as 'Above Target' (revenue >= target), 'Below Target - Watch' (shortfall <= 15%),
-- or 'Below Target - Critical' (shortfall > 15%).
SELECT 
    ct.cuisine,
    ct.target_revenue_inr,
    COALESCE(rev.total_revenue, 0) AS total_revenue,
    (ct.target_revenue_inr - COALESCE(rev.total_revenue, 0)) AS variance,
    (((COALESCE(rev.total_revenue, 0) - ct.target_revenue_inr) * 100.0) / ct.target_revenue_inr) AS percentage_variance,
    CASE 
        WHEN COALESCE(rev.total_revenue, 0) >= ct.target_revenue_inr THEN 'Above Target'
        WHEN (((COALESCE(rev.total_revenue, 0) - ct.target_revenue_inr) * 100.0) / ct.target_revenue_inr) >= -15.0 THEN 'Below Target - Watch'
        ELSE 'Below Target - Critical'
    END AS performance_tag
FROM cuisine_targets ct
LEFT JOIN (
    SELECT 
        r.cuisine,
        SUM(o.amount_inr) AS total_revenue
    FROM orders o
    JOIN restaurants r ON o.restaurant_id = r.restaurant_id
    WHERE o.status = 'Delivered'
    GROUP BY r.cuisine
) rev ON ct.cuisine = rev.cuisine
ORDER BY total_revenue DESC;
