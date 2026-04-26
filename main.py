"""
Student Management System — Interactive CLI
Author: Syed Shiraz Ahmad
GitHub: github.com/shirazahmad2004
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.student_manager import StudentManager


def print_banner():
    print("\n" + "=" * 55)
    print("       STUDENT MANAGEMENT SYSTEM")
    print("       Author: Syed Shiraz Ahmad")
    print("=" * 55)


def print_menu():
    print("\n── MENU ───────────────────────────────────────")
    print("  1. Add New Student")
    print("  2. View All Students")
    print("  3. Search Student")
    print("  4. View Student Details + Courses")
    print("  5. Update Student")
    print("  6. Deactivate Student")
    print("  7. Department Statistics")
    print("  8. View Attendance Summary")
    print("  0. Exit")
    print("────────────────────────────────────────────────")


def display_students(students):
    if not students:
        print("  No students found.")
        return
    print(f"\n{'ID':<5} {'Name':<25} {'Email':<35} {'Phone':<15}")
    print("-" * 82)
    for s in students:
        name = f"{s['first_name']} {s['last_name']}"
        print(f"{s['student_id']:<5} {name:<25} {s['email']:<35} {str(s['phone'] or ''):<15}")


def add_student_flow():
    print("\n── Add New Student ─────────────────────────────")
    first = input("First Name : ").strip()
    last  = input("Last Name  : ").strip()
    email = input("Email      : ").strip()
    phone = input("Phone      : ").strip()
    dob   = input("DOB (YYYY-MM-DD, optional): ").strip() or None
    gender = input("Gender (Male/Female/Other): ").strip() or None
    address = input("Address    : ").strip()

    if not first or not last or not email:
        print("[Error] First name, last name, and email are required.")
        return

    StudentManager.add_student(first, last, email, phone, dob, gender, address)


def search_flow():
    keyword = input("\nEnter name or email to search: ").strip()
    results = StudentManager.search_students(keyword)
    display_students(results)


def update_flow():
    try:
        sid = int(input("\nEnter Student ID to update: "))
    except ValueError:
        print("[Error] Invalid ID.")
        return

    student = StudentManager.get_student_by_id(sid)
    if not student:
        print("[Error] Student not found.")
        return

    print(f"\nUpdating: {student['first_name']} {student['last_name']}")
    print("(Press Enter to keep current value)\n")

    updates = {}
    phone   = input(f"Phone [{student['phone']}]: ").strip()
    address = input(f"Address [{student['address']}]: ").strip()
    if phone:   updates["phone"]   = phone
    if address: updates["address"] = address

    if updates:
        StudentManager.update_student(sid, **updates)
    else:
        print("No changes made.")


def stats_flow():
    print("\n── Department Statistics ───────────────────────")
    stats = StudentManager.get_department_stats()
    if not stats:
        print("  No data available.")
        return
    print(f"\n{'Department':<25} {'Students':<12} {'Avg Grade':<10}")
    print("-" * 50)
    for row in stats:
        print(f"{row['department']:<25} {row['total_students']:<12} {row['avg_grade']:<10}")


def main():
    print_banner()
    while True:
        print_menu()
        choice = input("Enter choice: ").strip()

        if choice == "1":
            add_student_flow()
        elif choice == "2":
            students = StudentManager.get_all_students()
            display_students(students)
        elif choice == "3":
            search_flow()
        elif choice == "4":
            try:
                sid = int(input("\nEnter Student ID: "))
                records = StudentManager.get_student_with_courses(sid)
                if records:
                    print(f"\nCourses for {records[0]['first_name']} {records[0]['last_name']}:")
                    print(f"{'Course':<35} {'Semester':<12} {'Grade':<8} {'Status'}")
                    print("-" * 70)
                    for r in records:
                        print(f"{r['course_name']:<35} {r['semester']:<12} "
                              f"{str(r['grade'] or 'N/A'):<8} {r['status']}")
                else:
                    print("No course records found.")
            except ValueError:
                print("[Error] Invalid ID.")
        elif choice == "5":
            update_flow()
        elif choice == "6":
            try:
                sid = int(input("\nEnter Student ID to deactivate: "))
                StudentManager.deactivate_student(sid)
            except ValueError:
                print("[Error] Invalid ID.")
        elif choice == "7":
            stats_flow()
        elif choice == "8":
            try:
                sid = int(input("\nEnter Student ID: "))
                rows = StudentManager.get_attendance_summary(sid)
                if rows:
                    print(f"\n{'Course':<30} {'Total':<8} {'Present':<10} {'Attendance %'}")
                    print("-" * 60)
                    for r in rows:
                        print(f"{r['course_name']:<30} {r['total_classes']:<8} "
                              f"{r['present']:<10} {r['attendance_pct']}%")
                else:
                    print("No attendance data.")
            except ValueError:
                print("[Error] Invalid ID.")
        elif choice == "0":
            print("\nGoodbye!\n")
            sys.exit(0)
        else:
            print("[Error] Invalid choice. Try again.")


if __name__ == "__main__":
    main()
