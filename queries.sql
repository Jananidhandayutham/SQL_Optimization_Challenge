-- Top Performing Students

SELECT
    s.student_id,
    s.name,
    c.course_name,
    sc.marks
FROM Scores sc
JOIN Students s
ON sc.student_id = s.student_id
JOIN Courses c
ON sc.course_id = c.course_id
ORDER BY sc.marks DESC
LIMIT 10;

-- Most Enrolled Courses

SELECT
    c.course_name,
    COUNT(e.student_id) AS Total_Students
FROM Enrollments e
JOIN Courses c
ON e.course_id = c.course_id
GROUP BY c.course_name
ORDER BY Total_Students DESC;

-- Average Marks by Course

SELECT
    c.course_name,
    ROUND(AVG(sc.marks),2) AS Average_Marks
FROM Scores sc
JOIN Courses c
ON sc.course_id = c.course_id
GROUP BY c.course_name
ORDER BY Average_Marks DESC;

-- Monthly Enrollment Statistics

SELECT
    strftime('%Y-%m', enrollment_date) AS Month,
    COUNT(*) AS Total_Enrollments
FROM Enrollments
GROUP BY Month
ORDER BY Month;

-- Attendance Statistics

SELECT
    ROUND(
        SUM(CASE WHEN present=1 THEN 1 ELSE 0 END)*100.0
        /COUNT(*),
        2
    ) AS Attendance_Percentage
FROM Attendance;

-- Highest Attendance

SELECT
    student_id,
    ROUND(AVG(present)*100,2) AS Attendance_Percentage
FROM Attendance
GROUP BY student_id
ORDER BY Attendance_Percentage DESC
LIMIT 10;

-- Lowest Attendance

SELECT
    student_id,
    ROUND(AVG(present)*100,2) AS Attendance_Percentage
FROM Attendance
GROUP BY student_id
ORDER BY Attendance_Percentage ASC
LIMIT 10;

-- Department-wise Performance

SELECT
    s.department,
    ROUND(AVG(sc.marks),2) AS Average_Marks
FROM Students s
JOIN Scores sc
ON s.student_id=sc.student_id
GROUP BY s.department
ORDER BY Average_Marks DESC;

-- Course-wise Pass Percentage

SELECT
    c.course_name,
    ROUND(
        SUM(CASE WHEN sc.marks>=40 THEN 1 ELSE 0 END)
        *100.0/COUNT(*),
        2
    ) AS Pass_Percentage
FROM Scores sc
JOIN Courses c
ON sc.course_id=c.course_id
GROUP BY c.course_name
ORDER BY Pass_Percentage DESC;