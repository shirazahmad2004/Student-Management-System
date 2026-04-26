"""
Student CRUD Operations
Author: Syed Shiraz Ahmad
"""

from mysql.connector import Error
from .db_connection import DatabaseConnection


class StudentManager:
    """Handles all Create, Read, Update, Delete operations for students."""

    # ── CREATE ───────────────────────────────────────────────────────────────
    @staticmethod
    def add_student(first_name, last_name, email, phone=None,
                    dob=None, gender=None, address=None):
        """Insert a new student record. Returns new student_id or None."""
        query = """
            INSERT INTO students (first_name, last_name, email, phone,
                                  date_of_birth, gender, address)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """
        with DatabaseConnection() as db:
            try:
                cursor = db.connection.cursor()
                cursor.execute(query, (first_name, last_name, email,
                                       phone, dob, gender, address))
                student_id = cursor.lastrowid
                print(f"[OK] Student '{first_name} {last_name}' added. ID: {student_id}")
                return student_id
            except Error as e:
                print(f"[Error] Could not add student: {e}")
                return None

    # ── READ ─────────────────────────────────────────────────────────────────
    @staticmethod
    def get_all_students(active_only=True):
        """Fetch all student records."""
        query = "SELECT * FROM students"
        if active_only:
            query += " WHERE is_active = TRUE"
        query += " ORDER BY last_name, first_name"

        with DatabaseConnection() as db:
            try:
                cursor = db.connection.cursor(dictionary=True)
                cursor.execute(query)
                return cursor.fetchall()
            except Error as e:
                print(f"[Error] Could not fetch students: {e}")
                return []

    @staticmethod
    def get_student_by_id(student_id):
        """Fetch a single student by ID."""
        query = "SELECT * FROM students WHERE student_id = %s"
        with DatabaseConnection() as db:
            try:
                cursor = db.connection.cursor(dictionary=True)
                cursor.execute(query, (student_id,))
                return cursor.fetchone()
            except Error as e:
                print(f"[Error] Could not fetch student: {e}")
                return None

    @staticmethod
    def search_students(keyword):
        """Search students by name or email (parameterised — SQL-injection safe)."""
        query = """
            SELECT * FROM students
            WHERE (first_name LIKE %s OR last_name LIKE %s OR email LIKE %s)
              AND is_active = TRUE
            ORDER BY last_name
        """
        pattern = f"%{keyword}%"
        with DatabaseConnection() as db:
            try:
                cursor = db.connection.cursor(dictionary=True)
                cursor.execute(query, (pattern, pattern, pattern))
                return cursor.fetchall()
            except Error as e:
                print(f"[Error] Search failed: {e}")
                return []

    @staticmethod
    def get_student_with_courses(student_id):
        """Fetch student + all enrolled courses with grades."""
        query = """
            SELECT s.first_name, s.last_name, s.email,
                   c.course_name, c.course_code, e.semester, e.grade, e.status
            FROM students s
            JOIN enrollments e ON s.student_id = e.student_id
            JOIN courses     c ON e.course_id  = c.course_id
            WHERE s.student_id = %s
            ORDER BY e.semester, c.course_name
        """
        with DatabaseConnection() as db:
            try:
                cursor = db.connection.cursor(dictionary=True)
                cursor.execute(query, (student_id,))
                return cursor.fetchall()
            except Error as e:
                print(f"[Error] Could not fetch student courses: {e}")
                return []

    # ── UPDATE ───────────────────────────────────────────────────────────────
    @staticmethod
    def update_student(student_id, **kwargs):
        """
        Update student fields dynamically.
        Usage: update_student(1, phone='9999999999', address='Noida')
        """
        allowed = {"first_name", "last_name", "email", "phone",
                   "date_of_birth", "gender", "address"}
        fields = {k: v for k, v in kwargs.items() if k in allowed}
        if not fields:
            print("[Warning] No valid fields provided to update.")
            return False

        set_clause = ", ".join(f"{col} = %s" for col in fields)
        query = f"UPDATE students SET {set_clause} WHERE student_id = %s"
        values = list(fields.values()) + [student_id]

        with DatabaseConnection() as db:
            try:
                cursor = db.connection.cursor()
                cursor.execute(query, values)
                if cursor.rowcount:
                    print(f"[OK] Student ID {student_id} updated.")
                    return True
                else:
                    print(f"[Warning] No student found with ID {student_id}.")
                    return False
            except Error as e:
                print(f"[Error] Update failed: {e}")
                return False

    # ── DELETE (soft delete) ─────────────────────────────────────────────────
    @staticmethod
    def deactivate_student(student_id):
        """Soft-delete: mark student as inactive instead of hard delete."""
        query = "UPDATE students SET is_active = FALSE WHERE student_id = %s"
        with DatabaseConnection() as db:
            try:
                cursor = db.connection.cursor()
                cursor.execute(query, (student_id,))
                if cursor.rowcount:
                    print(f"[OK] Student ID {student_id} deactivated.")
                    return True
                return False
            except Error as e:
                print(f"[Error] Deactivation failed: {e}")
                return False

    # ── ANALYTICS ────────────────────────────────────────────────────────────
    @staticmethod
    def get_department_stats():
        """Get student count and average GPA per department."""
        query = """
            SELECT c.department,
                   COUNT(DISTINCT e.student_id) AS total_students,
                   ROUND(AVG(e.grade), 2)        AS avg_grade
            FROM enrollments e
            JOIN courses c ON e.course_id = c.course_id
            WHERE e.grade IS NOT NULL
            GROUP BY c.department
            ORDER BY avg_grade DESC
        """
        with DatabaseConnection() as db:
            try:
                cursor = db.connection.cursor(dictionary=True)
                cursor.execute(query)
                return cursor.fetchall()
            except Error as e:
                print(f"[Error] Could not fetch stats: {e}")
                return []

    @staticmethod
    def get_attendance_summary(student_id):
        """Return attendance percentage per course for a student."""
        query = """
            SELECT c.course_name,
                   COUNT(*)                                              AS total_classes,
                   SUM(CASE WHEN a.status = 'Present' THEN 1 ELSE 0 END) AS present,
                   ROUND(
                       SUM(CASE WHEN a.status = 'Present' THEN 1 ELSE 0 END) * 100.0
                       / COUNT(*), 2
                   ) AS attendance_pct
            FROM attendance a
            JOIN courses c ON a.course_id = c.course_id
            WHERE a.student_id = %s
            GROUP BY c.course_name
            ORDER BY attendance_pct DESC
        """
        with DatabaseConnection() as db:
            try:
                cursor = db.connection.cursor(dictionary=True)
                cursor.execute(query, (student_id,))
                return cursor.fetchall()
            except Error as e:
                print(f"[Error] Could not fetch attendance: {e}")
                return []
