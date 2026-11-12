-- ============================================================
-- 1683. Invalid Tweets
-- LeetCode SQL | Difficulty: Easy
-- ============================================================
-- Find tweet IDs where content length is strictly greater than 15.
--
-- Table: Tweets (tweet_id, content)
-- ============================================================

SELECT tweet_id
FROM tweets
WHERE LENGTH(content) > 15;
