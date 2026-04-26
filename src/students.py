"""
students.py - CRUD operations for Student Management System
"""

from database import get_connection
from datetime import datetime


# ─── CREATE ────────────────────────────────────────────────────────────────────

def add_student(roll_no, name, email, phone, department, year, cgpa):
    """Add a new student. Returns (success: bool, message: str)."""
    if not all([roll_no, name, email, department, year]):
        return False, "Required fields missing: roll_no, name, email, department, year."
    try:
        conn = get_connection()
        conn.execute(
            """INSERT INTO students (roll_no, name, email, phone, department, year, cgpa)
               VALUES (?, ?, ?, ?, ?, ?, ?)""",
            (roll_no.strip().upper(), name.strip(), email.strip().lower(),
             phone, department, int(year), float(cgpa) if cgpa else None)
        )
        conn.commit()
        conn.close()
        return True, f"Student '{name}' added successfully."
    except Exception as e:
        return False, f"Error: {e}"


# ─── READ ──────────────────────────────────────────────────────────────────────

def get_all_students():
    """Return list of all students."""
    conn = get_connection()
    rows = conn.execute(
        "SELECT * FROM students ORDER BY department, year, roll_no"
    ).fetchall()
    conn.close()
    return [dict(r) for r in rows]


def get_student_by_id(student_id):
    """Return a single student by ID."""
    conn = get_connection()
    row = conn.execute("SELECT * FROM students WHERE id = ?", (student_id,)).fetchone()
    conn.close()
    return dict(row) if row else None


def search_students(query):
    """Search students by name, roll_no, email, or department."""
    q = f"%{query.lower()}%"
    conn = get_connection()
    rows = conn.execute(
        """SELECT * FROM students
           WHERE LOWER(name) LIKE ?
              OR LOWER(roll_no) LIKE ?
              OR LOWER(email) LIKE ?
              OR LOWER(department) LIKE ?
           ORDER BY name""",
        (q, q, q, q)
    ).fetchall()
    conn.close()
    return [dict(r) for r in rows]


def get_students_by_department(dept):
    """Return all students in a given department."""
    conn = get_connection()
    rows = conn.execute(
        "SELECT * FROM students WHERE LOWER(department) = LOWER(?) ORDER BY cgpa DESC",
        (dept,)
    ).fetchall()
    conn.close()
    return [dict(r) for r in rows]


def get_top_students(limit=5):
    """Return top N students by CGPA."""
    conn = get_connection()
    rows = conn.execute(
        "SELECT * FROM students WHERE cgpa IS NOT NULL ORDER BY cgpa DESC LIMIT ?",
        (limit,)
    ).fetchall()
    conn.close()
    return [dict(r) for r in rows]


def get_statistics():
    """Return summary statistics for dashboard."""
    conn = get_connection()
    stats = {}
    stats["total_students"]   = conn.execute("SELECT COUNT(*) FROM students").fetchone()[0]
    stats["total_courses"]    = conn.execute("SELECT COUNT(*) FROM courses").fetchone()[0]
    stats["total_enrollments"]= conn.execute("SELECT COUNT(*) FROM enrollments").fetchone()[0]
    stats["avg_cgpa"]         = conn.execute("SELECT ROUND(AVG(cgpa),2) FROM students").fetchone()[0]
    stats["dept_counts"]      = dict(conn.execute(
        "SELECT department, COUNT(*) FROM students GROUP BY department ORDER BY COUNT(*) DESC"
    ).fetchall())
    stats["year_counts"]      = dict(conn.execute(
        "SELECT year, COUNT(*) FROM students GROUP BY year ORDER BY year"
    ).fetchall())
    conn.close()
    return stats


# ─── UPDATE ────────────────────────────────────────────────────────────────────

def update_student(student_id, **kwargs):
    """Update student fields. Pass keyword args like name='New Name', cgpa=9.0."""
    allowed = {"name", "email", "phone", "department", "year", "cgpa"}
    updates = {k: v for k, v in kwargs.items() if k in allowed and v is not None}
    if not updates:
        return False, "No valid fields to update."
    updates["updated_at"] = datetime.now().isoformat()
    cols = ", ".join(f"{k} = ?" for k in updates)
    vals = list(updates.values()) + [student_id]
    try:
        conn = get_connection()
        cursor = conn.execute(f"UPDATE students SET {cols} WHERE id = ?", vals)
        conn.commit()
        conn.close()
        if cursor.rowcount == 0:
            return False, f"No student found with ID {student_id}."
        return True, f"Student ID {student_id} updated successfully."
    except Exception as e:
        return False, f"Error: {e}"


# ─── DELETE ────────────────────────────────────────────────────────────────────

def delete_student(student_id):
    """Delete a student by ID (cascades to enrollments & attendance)."""
    try:
        conn = get_connection()
        cursor = conn.execute("DELETE FROM students WHERE id = ?", (student_id,))
        conn.commit()
        conn.close()
        if cursor.rowcount == 0:
            return False, f"No student found with ID {student_id}."
        return True, f"Student ID {student_id} deleted successfully."
    except Exception as e:
        return False, f"Error: {e}"


# ─── ENROLLMENT ────────────────────────────────────────────────────────────────

def enroll_student(student_id, course_id, semester):
    """Enroll a student in a course for a given semester."""
    try:
        conn = get_connection()
        conn.execute(
            "INSERT INTO enrollments (student_id, course_id, semester) VALUES (?,?,?)",
            (student_id, course_id, semester)
        )
        conn.commit()
        conn.close()
        return True, "Enrollment successful."
    except Exception as e:
        return False, f"Error: {e}"


def get_student_courses(student_id):
    """Return all courses a student is enrolled in."""
    conn = get_connection()
    rows = conn.execute(
        """SELECT c.code, c.name, c.credits, e.grade, e.semester
           FROM enrollments e
           JOIN courses c ON e.course_id = c.id
           WHERE e.student_id = ?
           ORDER BY e.semester""",
        (student_id,)
    ).fetchall()
    conn.close()
    return [dict(r) for r in rows]
