-- ============================================================
-- 584. Find Customer Referee
-- LeetCode SQL | Difficulty: Easy
-- ============================================================
-- Find names of customers NOT referred by customer with id = 2.
-- Must handle NULL values (customers with no referee).
--
-- Table: Customer (id, name, referee_id)
-- ============================================================

SELECT name
FROM customer
WHERE referee_id <> 2 OR referee_id IS NULL;
