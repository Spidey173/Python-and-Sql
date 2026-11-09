-- ============================================================
-- 1757. Recyclable and Low Fat Products
-- LeetCode SQL | Difficulty: Easy
-- ============================================================
-- Return the ids of products that are both low fat AND recyclable.
--
-- Table: Products (product_id, low_fats, recyclable)
-- ============================================================

SELECT product_id
FROM products
WHERE low_fats = 'Y' AND recyclable = 'Y';
