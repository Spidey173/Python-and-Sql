-- ============================================================
-- 595. Big Countries
-- LeetCode SQL | Difficulty: Easy
-- ============================================================
-- A country is big if it has an area >= 3,000,000 km²
-- OR a population >= 25,000,000.
--
-- Table: World (name, continent, area, population, gdp)
-- ============================================================

SELECT name, population, area
FROM world
WHERE area >= 3000000 OR population >= 25000000;
