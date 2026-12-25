# Write your MySQL query statement below
WITH stats AS (
    SELECT student_id, COUNT(*) AS total_sessions, COUNT(DISTINCT subject) AS cycle_length
    FROM study_sessions GROUP BY student_id
),
ordered AS (
    SELECT ss.student_id, ss.subject, ss.session_date, ss.hours_studied,
           ROW_NUMBER() OVER (PARTITION BY ss.student_id ORDER BY ss.session_date, ss.session_id) AS rn,
           LAG(ss.session_date) OVER (PARTITION BY ss.student_id ORDER BY ss.session_date, ss.session_id) AS prev_date
    FROM study_sessions ss
),
gap_ok AS (
    SELECT student_id FROM ordered GROUP BY student_id
    HAVING SUM(prev_date IS NOT NULL AND DATEDIFF(session_date, prev_date) > 2) = 0
),
periodic_ok AS (
    SELECT o.student_id
    FROM ordered o
    JOIN stats st ON st.student_id=o.student_id
    JOIN ordered nxt ON nxt.student_id=o.student_id AND nxt.rn=o.rn+st.cycle_length
    WHERE o.rn + st.cycle_length <= st.total_sessions
    GROUP BY o.student_id
    HAVING SUM(o.subject <> nxt.subject) = 0
)
SELECT s.student_id, s.student_name, s.major, st.cycle_length,
       SUM(o.hours_studied) AS total_study_hours
FROM students s
JOIN stats st ON st.student_id=s.student_id
JOIN ordered o ON o.student_id=s.student_id
JOIN gap_ok g ON g.student_id=s.student_id
JOIN periodic_ok p ON p.student_id=s.student_id
WHERE st.cycle_length >= 3 AND st.total_sessions >= 2*st.cycle_length
GROUP BY s.student_id, s.student_name, s.major, st.cycle_length
ORDER BY st.cycle_length DESC, total_study_hours DESC;
