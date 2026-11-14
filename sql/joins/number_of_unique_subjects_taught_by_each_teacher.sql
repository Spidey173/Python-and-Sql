-- ============================================================
-- 2356. Number of Unique Subjects Taught by Each Teacher
-- LeetCode SQL | Difficulty: Easy
-- ============================================================
-- Count the number of unique subjects each teacher teaches.
--
-- Table: Teacher (teacher_id, subject_id, dept_id)
-- ============================================================

SELECT
    teacher_id,
    COUNT(DISTINCT subject_id) AS cnt
FROM Teacher
GROUP BY teacher_id;
