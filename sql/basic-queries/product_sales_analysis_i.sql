-- ============================================================
-- 1068. Product Sales Analysis I
-- LeetCode SQL | Difficulty: Easy
-- ============================================================
-- Report the product name, year, and price for each sale.
--
-- Tables: Sales (sale_id, product_id, year, price)
--         Product (product_id, product_name)
-- ============================================================

SELECT Product.product_name, Sales.year, Sales.price
FROM Sales
JOIN Product ON Sales.product_id = Product.product_id;
