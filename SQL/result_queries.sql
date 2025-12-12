-- result_queries.sql
-- 1) Total and percentage per student
SELECT s.roll_no, s.name,
       SUM(m.marks_obtained) AS total_marks,
       SUM(m.max_marks) AS max_total,
       ROUND( (SUM(m.marks_obtained)*100.0) / SUM(m.max_marks), 2) AS percentage
FROM students s
JOIN marks m ON s.student_id = m.student_id
GROUP BY s.student_id
ORDER BY percentage DESC;

-- 2) Subject-wise average
SELECT subj.subject_name,
       ROUND(AVG(m.marks_obtained),2) AS avg_mark
FROM marks m
JOIN subjects subj ON m.subject_id = subj.subject_id
GROUP BY subj.subject_id;

-- 3) Students below threshold (e.g., < 50% in any subject)
SELECT s.roll_no, s.name, subj.subject_name, m.marks_obtained
FROM marks m
JOIN students s ON m.student_id = s.student_id
JOIN subjects subj ON subj.subject_id = m.subject_id
WHERE (m.marks_obtained * 100.0 / m.max_marks) < 50;
