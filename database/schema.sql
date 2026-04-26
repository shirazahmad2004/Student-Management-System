-- ============================================================
-- Student Management System - Database Schema
-- Author: Syed Shiraz Ahmad
-- ============================================================

CREATE DATABASE IF NOT EXISTS student_management_db;
USE student_management_db;

-- Students Table
CREATE TABLE IF NOT EXISTS students (
    student_id    INT AUTO_INCREMENT PRIMARY KEY,
    first_name    VARCHAR(50)  NOT NULL,
    last_name     VARCHAR(50)  NOT NULL,
    email         VARCHAR(100) NOT NULL UNIQUE,
    phone         VARCHAR(15),
    date_of_birth DATE,
    gender        ENUM('Male', 'Female', 'Other'),
    address       TEXT,
    enrollment_date DATE DEFAULT (CURRENT_DATE),
    is_active     BOOLEAN DEFAULT TRUE,
    created_at    TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at    TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- Courses Table
CREATE TABLE IF NOT EXISTS courses (
    course_id   INT AUTO_INCREMENT PRIMARY KEY,
    course_code VARCHAR(10)  NOT NULL UNIQUE,
    course_name VARCHAR(100) NOT NULL,
    credits     INT          NOT NULL,
    department  VARCHAR(50),
    instructor  VARCHAR(100),
    created_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Enrollments Table
CREATE TABLE IF NOT EXISTS enrollments (
    enrollment_id INT AUTO_INCREMENT PRIMARY KEY,
    student_id    INT NOT NULL,
    course_id     INT NOT NULL,
    semester      VARCHAR(20),
    grade         DECIMAL(4,2),
    status        ENUM('Enrolled', 'Completed', 'Dropped') DEFAULT 'Enrolled',
    enrolled_at   TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (student_id) REFERENCES students(student_id) ON DELETE CASCADE,
    FOREIGN KEY (course_id)  REFERENCES courses(course_id)  ON DELETE CASCADE,
    UNIQUE KEY unique_enrollment (student_id, course_id, semester)
);

-- Attendance Table
CREATE TABLE IF NOT EXISTS attendance (
    attendance_id INT AUTO_INCREMENT PRIMARY KEY,
    student_id    INT  NOT NULL,
    course_id     INT  NOT NULL,
    date          DATE NOT NULL,
    status        ENUM('Present', 'Absent', 'Late') DEFAULT 'Present',
    FOREIGN KEY (student_id) REFERENCES students(student_id) ON DELETE CASCADE,
    FOREIGN KEY (course_id)  REFERENCES courses(course_id)  ON DELETE CASCADE
);

-- Indexes for performance optimisation
CREATE INDEX idx_students_email    ON students(email);
CREATE INDEX idx_enrollments_student ON enrollments(student_id);
CREATE INDEX idx_attendance_student  ON attendance(student_id);
CREATE INDEX idx_attendance_date     ON attendance(date);

-- Sample Data
INSERT INTO courses (course_code, course_name, credits, department, instructor) VALUES
('CS101', 'Introduction to Programming',   4, 'Computer Science', 'Dr. Sharma'),
('CS201', 'Data Structures & Algorithms',  4, 'Computer Science', 'Dr. Verma'),
('MA101', 'Engineering Mathematics I',     3, 'Mathematics',      'Dr. Gupta'),
('CS301', 'Database Management Systems',   4, 'Computer Science', 'Dr. Khan'),
('CS401', 'Machine Learning',              4, 'Computer Science', 'Dr. Singh');

INSERT INTO students (first_name, last_name, email, phone, date_of_birth, gender, address) VALUES
('Rahul',   'Sharma',  'rahul.sharma@example.com',  '9876543210', '2003-05-15', 'Male',   'Delhi'),
('Priya',   'Verma',   'priya.verma@example.com',   '9876543211', '2003-08-22', 'Female', 'Mumbai'),
('Amit',    'Singh',   'amit.singh@example.com',    '9876543212', '2002-12-01', 'Male',   'Bangalore'),
('Sneha',   'Gupta',   'sneha.gupta@example.com',   '9876543213', '2003-03-10', 'Female', 'Hyderabad'),
('Arjun',   'Patel',   'arjun.patel@example.com',   '9876543214', '2002-07-19', 'Male',   'Ahmedabad');
