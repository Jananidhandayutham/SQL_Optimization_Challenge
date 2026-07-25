import sqlite3
import time

# Connect to the SQLite database
conn = sqlite3.connect("student.db")
cursor = conn.cursor()

def drop_indexes():
    indexes = [
        "idx_students_department",
        "idx_scores_student",
        "idx_scores_course",
        "idx_scores_marks",
        "idx_enrollment_student",
        "idx_enrollment_course",
        "idx_enrollment_date",
        "idx_attendance_student",
        "idx_attendance_course",
        "idx_attendance_date"
    ]

    for idx in indexes:
        cursor.execute(f"DROP INDEX IF EXISTS {idx}")

    conn.commit()

queries = {

    "Top Performing Students": """
    SELECT s.student_id, s.name, c.course_name, sc.marks
    FROM Scores sc
    JOIN Students s ON sc.student_id = s.student_id
    JOIN Courses c ON sc.course_id = c.course_id
    ORDER BY sc.marks DESC
    LIMIT 10;
    """,

    "Most Enrolled Courses": """
    SELECT c.course_name, COUNT(e.student_id) AS Total_Students
    FROM Enrollments e
    JOIN Courses c ON e.course_id = c.course_id
    GROUP BY c.course_name
    ORDER BY Total_Students DESC;
    """,

    "Average Marks by Course": """
    SELECT c.course_name, ROUND(AVG(sc.marks),2)
    FROM Scores sc
    JOIN Courses c ON sc.course_id = c.course_id
    GROUP BY c.course_name;
    """,

    "Monthly Student Enrollment Statistics": """
    SELECT strftime('%Y-%m', enrollment_date) AS Month,
           COUNT(*)
    FROM Enrollments
    GROUP BY Month
    ORDER BY Month;
    """,

    "Attendance Statistics": """
    SELECT
        ROUND(
            SUM(CASE WHEN present=1 THEN 1 ELSE 0 END)
            *100.0/COUNT(*),2
        )
    FROM Attendance;
    """,

    "Highest Attendance Percentage": """
    SELECT student_id,
           ROUND(AVG(present)*100,2) AS Attendance
    FROM Attendance
    GROUP BY student_id
    ORDER BY Attendance DESC
    LIMIT 10;
    """,

    "Lowest Attendance Percentage": """
    SELECT student_id,
           ROUND(AVG(present)*100,2) AS Attendance
    FROM Attendance
    GROUP BY student_id
    ORDER BY Attendance ASC
    LIMIT 10;
    """,

    "Department-wise Student Performance": """
    SELECT s.department,
           ROUND(AVG(sc.marks),2)
    FROM Students s
    JOIN Scores sc
        ON s.student_id=sc.student_id
    GROUP BY s.department;
    """,

    "Course-wise Pass Percentage": """
    SELECT c.course_name,
           ROUND(
             SUM(CASE WHEN sc.marks>=40 THEN 1 ELSE 0 END)
             *100.0/COUNT(*),2
           ) AS Pass_Percentage
    FROM Scores sc
    JOIN Courses c
        ON sc.course_id=c.course_id
    GROUP BY c.course_name;
    """
}


def measure_execution():
    execution_times = {}

    for name, query in queries.items():

        start = time.perf_counter()

        cursor.execute(query)
        cursor.fetchall()

        end = time.perf_counter()

        execution_times[name] = end - start

    return execution_times


print("=" * 110)
print("SQL QUERY PERFORMANCE ANALYSIS")
print("=" * 110)

print("Removing existing indexes...\n")

drop_indexes()

print("All indexes removed.\n")

print("Running Queries BEFORE Creating Indexes...\n")

before = measure_execution()

print("Creating Indexes...\n")

# Read all indexes from indexes.sql
with open("indexes.sql", "r") as file:
    cursor.executescript(file.read())

conn.commit()

print("Indexes Created Successfully!\n")

print("Running Queries AFTER Creating Indexes...\n")

after = measure_execution()

print("=" * 130)
print(f'{"Query":45} {"Before(s)":>12} {"After(s)":>12} {"Improvement":>18}')
print("=" * 130)

for query in queries:

    before_time = before[query]
    after_time = after[query]

    improvement = ((before_time-after_time)/before_time)*100

    print(f"{query:45}{before_time:12.6f}{after_time:12.6f}{improvement:17.2f}%")

print("=" * 130)

conn.close()