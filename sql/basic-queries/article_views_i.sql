-- ============================================================
-- 1148. Article Views I
-- LeetCode SQL | Difficulty: Easy
-- ============================================================
-- Find all authors that viewed at least one of their own articles.
-- Return sorted by id in ascending order.
--
-- Table: Views (article_id, author_id, viewer_id, view_date)
-- ============================================================

SELECT DISTINCT author_id AS id
FROM views
WHERE author_id = viewer_id
ORDER BY id;
