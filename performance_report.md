# SQL Optimization Challenge - Technical Report

## 1. Database Design Decisions

The Student Database Management System was designed using a relational database approach. Separate tables were created for Students, Courses, Enrollments, Attendance, and Scores. Each table represents a single entity and is connected using primary keys and foreign keys.

### Tables

- Students
- Courses
- Enrollments
- Attendance
- Scores

### Design Decisions

- Used `student_id` as the Primary Key in the Students table.
- Used `course_id` as the Primary Key in the Courses table.
- Used Foreign Keys in Enrollments, Attendance, and Scores to maintain relationships.
- Applied constraints such as NOT NULL, UNIQUE, and CHECK to ensure data integrity.
- Chose SQLite because it is lightweight and suitable for demonstrating SQL optimization techniques.

---

## 2. Normalization Approach

The database schema follows the principles of Third Normal Form (3NF).

### First Normal Form (1NF)

- Each column contains atomic values.
- No repeating groups are present.

### Second Normal Form (2NF)

- Every non-key attribute depends on the whole primary key.
- Student and course information are stored separately.

### Third Normal Form (3NF)

- Removed redundant data.
- Student details are stored only in the Students table.
- Course details are stored only in the Courses table.
- Enrollment, Attendance, and Scores reference Students and Courses using foreign keys.

### Benefits

- Reduced data redundancy
- Improved consistency
- Easier maintenance
- Better scalability

---

## 3. Indexing Strategy

Indexes were created on columns that are frequently used in JOIN, WHERE, ORDER BY, and GROUP BY operations.

### Indexes Created

- Students(department)
- Scores(student_id)
- Scores(course_id)
- Scores(marks)
- Enrollments(student_id)
- Enrollments(course_id)
- Enrollments(enrollment_date)
- Attendance(student_id)
- Attendance(course_id)
- Attendance(attendance_date)

### Why These Indexes?

- Improve JOIN performance between related tables.
- Speed up filtering using student IDs, course IDs, and dates.
- Improve sorting and aggregation queries such as averages and counts.
- Improve department-wise reports.

### Trade-offs

Although indexes improve query performance, they require additional storage space and slightly increase the time needed for INSERT and UPDATE operations because the indexes must also be maintained.

---

## 4. Query Optimization Techniques

The following optimization techniques were used:

- Used INNER JOIN only where required.
- Selected only required columns instead of using SELECT *.
- Used GROUP BY for aggregation.
- Used ORDER BY with LIMIT to retrieve only top results.
- Created indexes on frequently searched columns.
- Designed normalized tables to reduce duplicate data.

These techniques help reduce query execution time, especially when working with large datasets.

---

## 5. Performance Comparison

Performance testing was carried out before and after creating indexes. The execution time of each query was measured before and after applying the indexing strategy.

| Query | Before (s) | After (s) | Improvement |
|--------|-----------:|----------:|------------:|
| Top Performing Students | 0.014535 | 0.000436 | 97.00% |
| Most Enrolled Courses | 0.012027 | 0.010894 | 9.42% |
| Average Marks by Course | 0.022381 | 0.025356 | -13.29% |
| Monthly Student Enrollment Statistics | 0.032136 | 0.020293 | 36.85% |
| Attendance Statistics | 0.006734 | 0.005474 | 18.72% |
| Highest Attendance Percentage | 0.146510 | 0.032473 | 77.84% |
| Lowest Attendance Percentage | 0.055018 | 0.027645 | 49.75% |
| Department-wise Student Performance | 0.026441 | 0.021145 | 20.03% |
| Course-wise Pass Percentage | 0.016048 | 0.022832 | -42.27% |

### Observation

The performance analysis shows that indexing reduced the execution time for most queries, particularly those involving joins and filtering. Some queries showed little improvement or slightly increased execution time, indicating that the effectiveness of indexing depends on the query structure and the database optimizer's execution plan.

---

## 6. Challenges Faced

During the implementation, the following challenges were encountered:

- Generating more than 100,000 realistic records.
- Maintaining relationships between multiple tables.
- Choosing appropriate columns for indexing.
- Measuring execution time accurately.
- Ensuring data integrity while inserting large volumes of records.

---

## 7. Possible Future Improvements

The following improvements can be made in future versions:

- Use Composite Indexes for more complex queries.
- Implement Stored Procedures (for MySQL/PostgreSQL).
- Partition very large tables.
- Add Views for frequently used reports.
- Use Materialized Views where supported.
- Implement query caching.
- Develop a web interface using Flask or Django.
- Deploy the database on PostgreSQL or MySQL for production use.

---

## Conclusion

The Student Database Management System was successfully implemented using a normalized relational database schema with over 100,000 records. Appropriate indexing strategies and optimized SQL queries improved the execution time of most queries, particularly those involving joins and filtering. The performance analysis demonstrates the importance of selecting suitable indexes based on query patterns and highlights the effectiveness of SQL optimization techniques for large datasets.