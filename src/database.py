"""
database.py - Database connection and schema setup
Student Management System
"""

import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), '..', 'database', 'students.db')


def get_connection():
    """Create and return a database connection."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # Allows dict-like access to rows
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def initialize_db():
    """Create all tables if they don't exist and seed sample data."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.executescript("""
        CREATE TABLE IF NOT EXISTS students (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            roll_no     TEXT UNIQUE NOT NULL,
            name        TEXT NOT NULL,
            email       TEXT UNIQUE NOT NULL,
            phone       TEXT,
            department  TEXT NOT NULL,
            year        INTEGER NOT NULL CHECK(year BETWEEN 1 AND 5),
            cgpa        REAL CHECK(cgpa BETWEEN 0.0 AND 10.0),
            created_at  TEXT DEFAULT (datetime('now')),
            updated_at  TEXT DEFAULT (datetime('now'))
        );

        CREATE TABLE IF NOT EXISTS courses (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            code        TEXT UNIQUE NOT NULL,
            name        TEXT NOT NULL,
            credits     INTEGER NOT NULL,
            department  TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS enrollments (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id  INTEGER NOT NULL REFERENCES students(id) ON DELETE CASCADE,
            course_id   INTEGER NOT NULL REFERENCES courses(id) ON DELETE CASCADE,
            grade       TEXT,
            semester    TEXT NOT NULL,
            UNIQUE(student_id, course_id, semester)
        );

        CREATE TABLE IF NOT EXISTS attendance (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id  INTEGER NOT NULL REFERENCES students(id) ON DELETE CASCADE,
            course_id   INTEGER NOT NULL REFERENCES courses(id) ON DELETE CASCADE,
            date        TEXT NOT NULL,
            status      TEXT NOT NULL CHECK(status IN ('Present','Absent','Late')),
            UNIQUE(student_id, course_id, date)
        );
    """)

    # Seed sample data if empty
    if cursor.execute("SELECT COUNT(*) FROM students").fetchone()[0] == 0:
        _seed_data(cursor)

    conn.commit()
    conn.close()
    print("[✓] Database initialized successfully.")


def _seed_data(cursor):
    students = [
        ("CS2401", "Arjun Sharma",    "arjun.sharma@email.com",   "9876543210", "Computer Science", 2, 8.5),
        ("CS2402", "Priya Verma",     "priya.verma@email.com",    "9876543211", "Computer Science", 2, 9.1),
        ("CS2403", "Rohit Gupta",     "rohit.gupta@email.com",    "9876543212", "Computer Science", 3, 7.8),
        ("CS2404", "Sneha Patel",     "sneha.patel@email.com",    "9876543213", "Computer Science", 1, 8.2),
        ("CS2405", "Vikram Singh",    "vikram.singh@email.com",   "9876543214", "Computer Science", 4, 7.5),
        ("IT2401", "Anjali Mishra",   "anjali.mishra@email.com",  "9876543215", "Information Tech",  2, 8.9),
        ("IT2402", "Karan Joshi",     "karan.joshi@email.com",    "9876543216", "Information Tech",  3, 6.9),
        ("EC2401", "Deepika Rao",     "deepika.rao@email.com",    "9876543217", "Electronics",       2, 8.0),
        ("EC2402", "Manish Kumar",    "manish.kumar@email.com",   "9876543218", "Electronics",       1, 7.3),
        ("ME2401", "Pooja Tiwari",    "pooja.tiwari@email.com",   "9876543219", "Mechanical",        3, 8.7),
    ]
    cursor.executemany(
        "INSERT INTO students (roll_no,name,email,phone,department,year,cgpa) VALUES (?,?,?,?,?,?,?)",
        students
    )

    courses = [
        ("CS301", "Data Structures & Algorithms",   4, "Computer Science"),
        ("CS302", "Database Management Systems",    4, "Computer Science"),
        ("CS303", "Python Programming",             3, "Computer Science"),
        ("CS304", "Machine Learning",               4, "Computer Science"),
        ("IT301", "Web Technologies",               3, "Information Tech"),
        ("EC301", "Digital Electronics",            4, "Electronics"),
    ]
    cursor.executemany(
        "INSERT INTO courses (code,name,credits,department) VALUES (?,?,?,?)",
        courses
    )

    enrollments = [
        (1, 1, "A",  "2024-ODD"), (1, 2, "B+", "2024-ODD"),
        (2, 1, "O",  "2024-ODD"), (2, 3, "A+", "2024-ODD"),
        (3, 4, "B",  "2024-ODD"), (4, 1, "A",  "2024-ODD"),
        (5, 4, "A+", "2024-ODD"), (6, 5, "A",  "2024-ODD"),
    ]
    cursor.executemany(
        "INSERT INTO enrollments (student_id,course_id,grade,semester) VALUES (?,?,?,?)",
        enrollments
    )
    print("[✓] Sample data seeded.")
