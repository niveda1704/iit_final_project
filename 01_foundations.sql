-- ============================================================================
-- 01_foundations.sql: Foundational SQL Queries
-- ============================================================================

-- 1. SELECT / WHERE: Retrieve all restaurants located in Mumbai
SELECT restaurant_id, name, cuisine, city
FROM restaurants
WHERE city = 'Mumbai';

-- 2. DISTINCT: List every distinct cuisine offered across restaurants
SELECT DISTINCT cuisine
FROM restaurants
ORDER BY cuisine;

-- 3. ORDER BY + LIMIT: Find the 5 highest-value orders by amount_inr
SELECT order_id, customer_id, restaurant_id, order_date, amount_inr, status
FROM orders
ORDER BY amount_inr DESC
LIMIT 5;

-- 4. LIKE with %: Find restaurants whose name contains the keyword 'Junction'
SELECT restaurant_id, name, cuisine, city
FROM restaurants
WHERE name LIKE '%Junction%';

-- 5. IN: Retrieve customers located in either Mumbai or Bengaluru
SELECT customer_id, name, signup_date, city
FROM customers
WHERE city IN ('Mumbai', 'Bengaluru')
ORDER BY city, name;

-- 6a. BETWEEN: Retrieve orders with amount_inr between 500 and 1000 (inclusive)
SELECT order_id, restaurant_id, order_date, amount_inr, status
FROM orders
WHERE amount_inr BETWEEN 500 AND 1000
ORDER BY amount_inr ASC;

-- 6b. NOT BETWEEN: Retrieve orders with amount_inr outside the range 500 to 1000
SELECT order_id, restaurant_id, order_date, amount_inr, status
FROM orders
WHERE amount_inr NOT BETWEEN 500 AND 1000
ORDER BY amount_inr ASC;

-- 7. IS NULL: Retrieve orders with no rating recorded (Cancelled or Pending orders)
SELECT order_id, customer_id, restaurant_id, order_date, amount_inr, status, rating
FROM orders
WHERE rating IS NULL
ORDER BY order_id;
