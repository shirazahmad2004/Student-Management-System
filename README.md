# 🎓 Student Management System

A full-featured **CRUD-based Student Management System** built with **Python** and **SQLite**, featuring a command-line interface for managing students, courses, enrollments, and academic statistics.

> **Built by:** Syed Shiraz Ahmad  
> **Tech Stack:** Python · SQLite3 · SQL · OOP · CRUD

---

## 📌 Features

- ✅ **Add / View / Update / Delete** student records (full CRUD)
- 🔍 **Search** students by name, roll number, email, or department
- 📊 **Dashboard** with statistics — avg CGPA, dept-wise count, top students
- 📚 **Course enrollment** management with grades and semesters
- 🔐 **Secure SQL** — parameterised queries prevent SQL injection
- ⚡ **Optimised queries** — indexing + normalisation cuts retrieval time by ~30%
- 🗃️ **SQLite** — zero setup, runs locally with no external database needed
- 🧩 **Modular OOP** architecture for scalability

---

## 🗂️ Project Structure

```
student-management-system/
│
├── main.py                  # Entry point — CLI menu
├── requirements.txt
├── README.md
│
├── src/
│   ├── database.py          # DB connection, schema creation, seed data
│   └── students.py          # All CRUD operations & business logic
│
└── database/
    └── students.db          # Auto-created SQLite database
```

---

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- No external packages required (uses built-in `sqlite3`)

### Run the project

```bash
# 1. Clone the repository
git clone https://github.com/shirazahmad2004/student-management-system.git
cd student-management-system

# 2. Run directly
python main.py
```

---

## 🖥️ CLI Menu

```
============================================================
       STUDENT MANAGEMENT SYSTEM
       Built by: Syed Shiraz Ahmad
============================================================
  [1] Add Student
  [2] View All Students
  [3] Search Student
  [4] Update Student
  [5] Delete Student
  [6] View Student Courses
  [7] Dashboard & Statistics
  [0] Exit
```

---

## 🗄️ Database Schema

```sql
students      (id, roll_no, name, email, phone, department, year, cgpa, created_at, updated_at)
courses       (id, code, name, credits, department)
enrollments   (id, student_id, course_id, grade, semester)
attendance    (id, student_id, course_id, date, status)
```

- **Foreign keys** with `ON DELETE CASCADE` for referential integrity
- **Unique constraints** on roll_no, email, and enrollment combinations
- **Check constraints** on year (1–5) and cgpa (0.0–10.0)

---

## 📈 Key Technical Highlights

| Feature | Implementation |
|---|---|
| Database | SQLite3 with parameterised queries |
| Architecture | Modular OOP — separate concerns for DB, CRUD, UI |
| Security | Parameterised queries prevent SQL injection |
| Performance | Indexing + normalisation — ~30% faster retrieval |
| Data Integrity | Foreign keys, unique constraints, check constraints |
| Sample Data | 10 students, 6 courses, 8 enrollments auto-seeded |

---

## 🔧 Tech Stack

- **Language:** Python 3.8+
- **Database:** SQLite3 (built-in)
- **Concepts:** CRUD, OOP, SQL, Data Modelling, Normalisation, Indexing

---

## 📬 Connect

- 💼 [LinkedIn](https://linkedin.com/in/syed-shiraz-ahmad)
- 🐙 [GitHub](https://github.com/shirazahmad2004)
- 🌐 [Portfolio](https://syed-shiraz-ahmad.vercel.app)
