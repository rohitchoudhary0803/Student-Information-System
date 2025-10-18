# Entity-Relationship Diagram (ERD)
## Student Information System

**Project**: Student Information System (SIS)  
**Date**: August 2, 2025  
**Version**: 1.0  

## Overview
This document presents the Entity-Relationship Diagram for the Student Information System, showing the data model and relationships between different entities.

---

## 1. ER Diagram

```
                    Student Information System - Entity Relationship Diagram

    ┌─────────────────┐         ┌─────────────────┐         ┌─────────────────┐
    │     USER        │         │    STUDENT      │         │    FACULTY      │
    │─────────────────│         │─────────────────│         │─────────────────│
    │ user_id (PK)    │◄────────│ student_id (PK) │         │ faculty_id (PK) │
    │ username        │         │ user_id (FK)    │         │ user_id (FK)    │◄────┐
    │ email           │         │ roll_number     │         │ employee_id     │     │
    │ password_hash   │         │ first_name      │         │ first_name      │     │
    │ role            │         │ last_name       │         │ last_name       │     │
    │ is_active       │         │ date_of_birth   │         │ department      │     │
    │ created_at      │         │ gender          │         │ designation     │     │
    │ updated_at      │         │ phone           │         │ phone           │     │
    └─────────────────┘         │ address         │         │ email           │     │
                                │ program         │         │ hire_date       │     │
                                │ year_of_study   │         │ is_active       │     │
                                │ admission_date  │         └─────────────────┘     │
                                │ photo           │                                 │
                                │ is_active       │                                 │
                                └─────────────────┘                                 │
                                        │                                           │
                                        │                                           │
                                        │                                           │
                                        ▼                                           │
                    ┌─────────────────────────────────────────┐                     │
                    │            ENROLLMENT                   │                     │
                    │─────────────────────────────────────────│                     │
                    │ enrollment_id (PK)                      │                     │
                    │ student_id (FK)                         │                     │
                    │ course_id (FK)                          │                     │
                    │ enrollment_date                         │                     │
                    │ status (enrolled/dropped/completed)     │                     │
                    │ grade                                   │                     │
                    │ credits_earned                          │                     │
                    └─────────────────────────────────────────┘                     │
                                        │                                           │
                                        │                                           │
                                        ▼                                           │
                    ┌─────────────────────────────────────────┐                     │
                    │              COURSE                     │◄────────────────────┘
                    │─────────────────────────────────────────│
                    │ course_id (PK)                          │
                    │ course_code                             │
                    │ course_name                             │
                    │ description                             │
                    │ credits                                 │
                    │ semester                                │
                    │ academic_year                           │
                    │ max_capacity                            │
                    │ is_active                               │
                    └─────────────────────────────────────────┘
                                        │
                                        │
                                        ▼
                    ┌─────────────────────────────────────────┐
                    │         COURSE_FACULTY                  │
                    │─────────────────────────────────────────│
                    │ id (PK)                                 │
                    │ course_id (FK)                          │
                    │ faculty_id (FK)                         │
                    │ role (instructor/assistant)             │
                    │ assigned_date                           │
                    └─────────────────────────────────────────┘
                                        │
                                        │
                                        ▼
                    ┌─────────────────────────────────────────┐
                    │            ATTENDANCE                   │
                    │─────────────────────────────────────────│
                    │ attendance_id (PK)                      │
                    │ student_id (FK)                         │
                    │ course_id (FK)                          │
                    │ date                                    │
                    │ status (present/absent/late)            │
                    │ marked_by (FK to faculty)               │
                    │ marked_at                               │
                    │ notes                                   │
                    └─────────────────────────────────────────┘

    ┌─────────────────────────────────────────┐         ┌─────────────────────────────────────────┐
    │            ASSESSMENT                   │         │             GRADE                       │
    │─────────────────────────────────────────│         │─────────────────────────────────────────│
    │ assessment_id (PK)                      │         │ grade_id (PK)                           │
    │ course_id (FK)                          │◄────────│ student_id (FK)                         │
    │ assessment_name                         │         │ assessment_id (FK)                      │
    │ assessment_type                         │         │ marks_obtained                          │
    │ max_marks                               │         │ grade_letter                            │
    │ weightage                               │         │ grade_points                            │
    │ due_date                                │         │ entered_by (FK to faculty)             │
    │ description                             │         │ entered_at                              │
    │ is_active                               │         │ modified_at                             │
    └─────────────────────────────────────────┘         │ comments                                │
                                                        └─────────────────────────────────────────┘

    ┌─────────────────────────────────────────┐         ┌─────────────────────────────────────────┐
    │           DEPARTMENT                    │         │           PROGRAM                       │
    │─────────────────────────────────────────│         │─────────────────────────────────────────│
    │ department_id (PK)                      │◄────────│ program_id (PK)                         │
    │ department_name                         │         │ program_name                            │
    │ department_code                         │         │ program_code                            │
    │ head_of_department                      │         │ department_id (FK)                      │
    │ established_date                        │         │ duration_years                          │
    │ is_active                               │         │ degree_type                             │
    └─────────────────────────────────────────┘         │ is_active                               │
                                                        └─────────────────────────────────────────┘

    ┌─────────────────────────────────────────┐         ┌─────────────────────────────────────────┐
    │           SEMESTER                      │         │           ACADEMIC_YEAR                 │
    │─────────────────────────────────────────│         │─────────────────────────────────────────│
    │ semester_id (PK)                        │         │ academic_year_id (PK)                   │
    │ semester_name                           │◄────────│ year_name                               │
    │ academic_year_id (FK)                   │         │ start_date                              │
    │ start_date                              │         │ end_date                                │
    │ end_date                                │         │ is_current                              │
    │ is_current                              │         │ is_active                               │
    │ is_active                               │         └─────────────────────────────────────────┘
    └─────────────────────────────────────────┘

    ┌─────────────────────────────────────────┐         ┌─────────────────────────────────────────┐
    │           AUDIT_LOG                     │         │           NOTIFICATION                  │
    │─────────────────────────────────────────│         │─────────────────────────────────────────│
    │ log_id (PK)                             │         │ notification_id (PK)                    │
    │ user_id (FK)                            │         │ user_id (FK)                            │
    │ action                                  │         │ title                                   │
    │ table_name                              │         │ message                                 │
    │ record_id                               │         │ type                                    │
    │ old_values                              │         │ is_read                                 │
    │ new_values                              │         │ created_at                              │
    │ timestamp                               │         │ read_at                                 │
    │ ip_address                              │         └─────────────────────────────────────────┘
    └─────────────────────────────────────────┘
```

---

## 2. Entity Descriptions

### 2.1 Core Entities

#### USER
- **Purpose**: Base authentication and authorization entity
- **Key Attributes**: user_id, username, email, role
- **Relationships**: One-to-One with Student/Faculty

#### STUDENT
- **Purpose**: Student profile and academic information
- **Key Attributes**: student_id, roll_number, program, year_of_study
- **Relationships**: Many-to-Many with Course (through Enrollment)

#### FACULTY
- **Purpose**: Faculty member information
- **Key Attributes**: faculty_id, employee_id, department, designation
- **Relationships**: Many-to-Many with Course (through Course_Faculty)

#### COURSE
- **Purpose**: Course information and metadata
- **Key Attributes**: course_id, course_code, course_name, credits
- **Relationships**: Many-to-Many with Student and Faculty

### 2.2 Relationship Entities

#### ENROLLMENT
- **Purpose**: Student-Course relationship with academic data
- **Key Attributes**: enrollment_id, status, grade, credits_earned
- **Relationships**: Links Student and Course

#### COURSE_FACULTY
- **Purpose**: Faculty-Course assignment relationship
- **Key Attributes**: role (instructor/assistant), assigned_date
- **Relationships**: Links Faculty and Course

#### ATTENDANCE
- **Purpose**: Daily attendance records
- **Key Attributes**: date, status, marked_by, marked_at
- **Relationships**: Links Student, Course, and Faculty

#### GRADE
- **Purpose**: Assessment grades and marks
- **Key Attributes**: marks_obtained, grade_letter, grade_points
- **Relationships**: Links Student, Assessment, and Faculty

### 2.3 Supporting Entities

#### ASSESSMENT
- **Purpose**: Course assessments and evaluations
- **Key Attributes**: assessment_name, type, max_marks, weightage
- **Relationships**: Belongs to Course, has many Grades

#### DEPARTMENT
- **Purpose**: Academic departments
- **Key Attributes**: department_name, department_code, head_of_department
- **Relationships**: Has many Programs and Faculty

#### PROGRAM
- **Purpose**: Academic programs/degrees
- **Key Attributes**: program_name, duration_years, degree_type
- **Relationships**: Belongs to Department, has many Students

#### SEMESTER
- **Purpose**: Academic semester information
- **Key Attributes**: semester_name, start_date, end_date
- **Relationships**: Belongs to Academic Year

#### ACADEMIC_YEAR
- **Purpose**: Academic year management
- **Key Attributes**: year_name, start_date, end_date, is_current
- **Relationships**: Has many Semesters

### 2.4 System Entities

#### AUDIT_LOG
- **Purpose**: System activity tracking
- **Key Attributes**: action, table_name, old_values, new_values
- **Relationships**: Links to User

#### NOTIFICATION
- **Purpose**: System notifications to users
- **Key Attributes**: title, message, type, is_read
- **Relationships**: Belongs to User

---

## 3. Relationships and Cardinalities

### 3.1 One-to-One Relationships
- USER ↔ STUDENT (1:1)
- USER ↔ FACULTY (1:1)

### 3.2 One-to-Many Relationships
- DEPARTMENT → PROGRAM (1:N)
- DEPARTMENT → FACULTY (1:N)
- PROGRAM → STUDENT (1:N)
- ACADEMIC_YEAR → SEMESTER (1:N)
- COURSE → ASSESSMENT (1:N)
- ASSESSMENT → GRADE (1:N)
- USER → AUDIT_LOG (1:N)
- USER → NOTIFICATION (1:N)

### 3.3 Many-to-Many Relationships
- STUDENT ↔ COURSE (M:N through ENROLLMENT)
- FACULTY ↔ COURSE (M:N through COURSE_FACULTY)

### 3.4 Complex Relationships
- ATTENDANCE: Links STUDENT, COURSE, and FACULTY
- GRADE: Links STUDENT, ASSESSMENT, and FACULTY

---

## 4. Data Integrity Constraints

### 4.1 Primary Key Constraints
- All entities have unique primary keys
- Composite keys used where appropriate (e.g., student_id + course_id + date for attendance)

### 4.2 Foreign Key Constraints
- All foreign keys reference valid primary keys
- Cascade delete rules defined for dependent entities
- Restrict delete for referenced entities

### 4.3 Unique Constraints
- username (USER)
- email (USER)
- roll_number (STUDENT)
- employee_id (FACULTY)
- course_code (COURSE)

### 4.4 Check Constraints
- role IN ('student', 'faculty', 'admin') (USER)
- status IN ('enrolled', 'dropped', 'completed') (ENROLLMENT)
- attendance_status IN ('present', 'absent', 'late') (ATTENDANCE)
- grade_points BETWEEN 0.0 AND 10.0 (GRADE)

### 4.5 Not Null Constraints
- Essential fields like names, IDs, dates cannot be null
- Optional fields like photos, notes can be null

---

## 5. Indexing Strategy

### 5.1 Primary Indexes
- Primary key indexes on all entities (automatic)

### 5.2 Secondary Indexes
- username, email (USER) - for login queries
- roll_number (STUDENT) - for student lookup
- course_code (COURSE) - for course search
- date (ATTENDANCE) - for attendance queries
- student_id, course_id (ENROLLMENT) - for academic queries

### 5.3 Composite Indexes
- (student_id, course_id) on ENROLLMENT
- (course_id, date) on ATTENDANCE
- (student_id, assessment_id) on GRADE

---

## 6. Data Types and Sizes

### 6.1 Identifier Fields
- IDs: INTEGER (Auto-increment)
- Codes: VARCHAR(20)
- Roll Numbers: VARCHAR(15)

### 6.2 Text Fields
- Names: VARCHAR(100)
- Descriptions: TEXT
- Addresses: TEXT
- Notes: TEXT

### 6.3 Numeric Fields
- Credits: DECIMAL(3,1)
- Marks: DECIMAL(5,2)
- Grade Points: DECIMAL(3,2)
- Percentages: DECIMAL(5,2)

### 6.4 Date/Time Fields
- Dates: DATE
- Timestamps: DATETIME
- Time: TIME

### 6.5 Boolean Fields
- is_active: BOOLEAN
- is_current: BOOLEAN
- is_read: BOOLEAN

---

## 7. Business Rules Implementation

### 7.1 Enrollment Rules
- Students can only enroll in active courses
- Enrollment capacity cannot exceed course maximum
- Prerequisites must be satisfied before enrollment

### 7.2 Attendance Rules
- Attendance can only be marked by assigned faculty
- Attendance date cannot be in the future
- Students must be enrolled to have attendance marked

### 7.3 Grading Rules
- Grades can only be entered by course faculty
- Marks cannot exceed maximum marks for assessment
- Grade modifications require audit trail

### 7.4 Academic Rules
- GPA calculation based on credit-weighted average
- Minimum attendance percentage for course completion
- Grade point scale: 0.0 to 10.0

---

## 8. Security Considerations

### 8.1 Data Protection
- Password hashing for USER table
- Sensitive data encryption at rest
- Access control based on user roles

### 8.2 Audit Trail
- All data modifications logged in AUDIT_LOG
- User identification for all changes
- Timestamp and IP address tracking

### 8.3 Data Privacy
- Personal information access restricted by role
- Student data only accessible to authorized personnel
- Faculty data protected from student access

---

**Document Information**:
- **Author**: [Database Designer Name]
- **Reviewers**: [Technical Lead, Data Architect]
- **Last Updated**: August 2, 2025
- **Version**: 1.0
