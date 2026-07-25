# SQL Optimization Challenge

## Project Overview

This project implements a Student Database Management System using SQLite and Python. The objective is to design a normalized relational database, generate a large dataset, optimize SQL queries using indexes, and analyze query performance before and after indexing.

---

## Technologies Used

- Python
- SQLite
- SQL
- Faker
- DB Browser for SQLite
---

## Database Tables

- Students
- Courses
- Enrollments
- Attendance
- Scores

---

## Dataset

Total Records Generated: **100,020+**

| Table | Records |
|--------|--------:|
| Students | 10,000 |
| Courses | 20 |
| Enrollments | 20,000 |
| Attendance | 40,000 |
| Scores | 30,000 |

---

## Features

- Normalized Database Design (3NF)
- Primary Keys and Foreign Keys
- Synthetic Dataset Generation using Faker
- SQL Query Optimization
- Indexing Strategy
- Performance Analysis Before and After Indexing

---

## Performance Analysis

The project measures the execution time of multiple SQL queries before and after applying indexes.

The results show that:

- Most queries execute faster after indexing.
- Queries involving JOIN, WHERE, and ORDER BY benefit significantly from indexes.
- Some aggregation queries may show little improvement or slightly slower execution because SQLite's query optimizer selects the most suitable execution plan based on the query.

---

## Project Structure

```
SQL_Optimization_Challenge/
│
├── generate_data.py
├── performance.py
├── schema.sql
├── queries.sql
├── indexes.sql
├── student.db
├── README.md
└── performance_report.md
```

---

## How to Run

### 1. Install the required package

```bash
pip install Faker
```

### 2. Generate the database

```bash
python generate_data.py
```

### 3. Run the performance analysis

```bash
python performance.py
```

---

## Author

**Janani D**