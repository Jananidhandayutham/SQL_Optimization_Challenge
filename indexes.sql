-- Students
CREATE INDEX IF NOT EXISTS idx_students_department
ON Students(department);

-- Scores
CREATE INDEX IF NOT EXISTS idx_scores_student
ON Scores(student_id);

CREATE INDEX IF NOT EXISTS idx_scores_course
ON Scores(course_id);

CREATE INDEX IF NOT EXISTS idx_scores_marks
ON Scores(marks);

-- Enrollments
CREATE INDEX IF NOT EXISTS idx_enrollment_student
ON Enrollments(student_id);

CREATE INDEX IF NOT EXISTS idx_enrollment_course
ON Enrollments(course_id);

CREATE INDEX IF NOT EXISTS idx_enrollment_date
ON Enrollments(enrollment_date);

-- Attendance
CREATE INDEX IF NOT EXISTS idx_attendance_student
ON Attendance(student_id);

CREATE INDEX IF NOT EXISTS idx_attendance_course
ON Attendance(course_id);

CREATE INDEX IF NOT EXISTS idx_attendance_date
ON Attendance(attendance_date);