import sqlite3
import random
from faker import Faker
from datetime import datetime, timedelta

fake = Faker()

# Connect to SQLite database
conn = sqlite3.connect("student.db")
cursor = conn.cursor()

# Read and execute schema.sql
with open("schema.sql", "r") as file:
    cursor.executescript(file.read())

print("Database and tables created successfully!")

# Courses
print("Inserting Courses...")

courses = [
    "Python Programming",
    "Database Management",
    "Machine Learning",
    "Artificial Intelligence",
    "Data Structures",
    "Operating Systems",
    "Computer Networks",
    "Cloud Computing",
    "Cyber Security",
    "Software Engineering",
    "Web Development",
    "Data Analytics",
    "Java Programming",
    "C Programming",
    "Deep Learning",
    "Big Data",
    "Data Mining",
    "Statistics",
    "Computer Vision",
    "Natural Language Processing"
]

for i, course in enumerate(courses, start=1):
    cursor.execute(
        "INSERT INTO Courses (course_id, course_name) VALUES (?, ?)",
        (i, course)
    )

print("Courses inserted successfully!")

# Students
print("Generating Students...")

departments = [
    "Computer Science",
    "Artificial Intelligence",
    "Information Technology",
    "Electronics",
    "Mechanical"
]

students = []

for i in range(1, 10001):
    students.append((
        i,
        fake.name(),
        random.randint(18, 25),
        random.choice(["Male", "Female"]),
        random.choice(departments),
        fake.unique.email()
    ))

cursor.executemany("""
INSERT INTO Students
(student_id, name, age, gender, department, email)
VALUES (?, ?, ?, ?, ?, ?)
""", students)

print("10,000 Students inserted successfully!")

# Enrollments
print("Generating Enrollments...")

enrollments = []

for i in range(1, 20001):
    enrollments.append((
        i,
        random.randint(1, 10000),   # student_id
        random.randint(1, 20),      # course_id
        fake.date_between(start_date='-2y', end_date='today').strftime('%Y-%m-%d')
    ))

cursor.executemany("""
INSERT INTO Enrollments
(enrollment_id, student_id, course_id, enrollment_date)
VALUES (?, ?, ?, ?)
""", enrollments)

print("20,000 Enrollments inserted successfully!")

# Attendance records
print("Generating Attendance Records...")

attendance = []

for i in range(1, 40001):
    attendance.append((
        i,
        random.randint(1, 10000),   # student_id
        random.randint(1, 20),      # course_id
        fake.date_between(start_date='-1y', end_date='today').strftime('%Y-%m-%d'),
        random.choice([0, 1])       # present or absent
    ))

cursor.executemany("""
INSERT INTO Attendance
(attendance_id, student_id, course_id, attendance_date, present)
VALUES (?, ?, ?, ?, ?)
""", attendance)

print("40,000 Attendance records inserted successfully!")

# Score records
print("Generating Scores...")

scores = []

for i in range(1, 30001):
    scores.append((
        i,
        random.randint(1, 10000),   # student_id
        random.randint(1, 20),      # course_id
        random.randint(35, 100)     # marks
    ))

cursor.executemany("""
INSERT INTO Scores
(score_id, student_id, course_id, marks)
VALUES (?, ?, ?, ?)
""", scores)

print("30,000 Scores inserted successfully!")

# Save changes and close connection
conn.commit()
conn.close()

print("Database population completed successfully!")
print("Total records created: 100,020+")