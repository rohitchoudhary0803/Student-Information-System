# Data Flow Diagrams (DFD)
## Student Information System

**Project**: Student Information System (SIS)  
**Date**: August 2, 2025  
**Version**: 1.0  

## Overview
This document presents the Data Flow Diagrams for the Student Information System, showing how data flows through the system at different levels of abstraction.

---

## 1. Context Diagram (Level 0 DFD)

```
                        Student Information System - Context Diagram

    ┌─────────────┐                                                    ┌─────────────┐
    │   STUDENT   │                                                    │   FACULTY   │
    │             │                                                    │             │
    └─────────────┘                                                    └─────────────┘
           │                                                                  │
           │ Login Credentials                                                │ Login Credentials
           │ Profile Updates                                                  │ Course Data
           │                                                                  │ Attendance Data
           ▼                                                                  │ Grade Data
    ┌──────────────────────────────────────────────────────────────────────┐ │
    │                                                                      │ │
    │                  STUDENT INFORMATION SYSTEM                          │◄┘
    │                                                                      │
    │  • Student Profile Management    • Attendance Tracking              │
    │  • Course Enrollment            • Grade Management                   │
    │  • Academic Records             • Reporting System                   │
    │                                                                      │
    └──────────────────────────────────────────────────────────────────────┘
           │                                                                  │
           │ Student Profile                                                  │ Faculty Reports
           │ Academic Records                                                 │ Student Lists
           │ Attendance Reports                                               │ Grade Reports
           │ Grade Reports                                                    │
           ▼                                                                  ▼
    ┌─────────────┐                                                    ┌─────────────┐
    │    ADMIN    │                                                    │   REPORTS   │
    │    STAFF    │                                                    │   SYSTEM    │
    │             │                                                    │             │
    └─────────────┘                                                    └─────────────┘
           ▲
           │ User Management
           │ System Configuration
           │ Bulk Data Operations
```

**External Entities:**
- **Student**: Views profile, grades, attendance; updates contact info
- **Faculty**: Manages courses, marks attendance, enters grades
- **Admin Staff**: Manages users, students, system configuration
- **Reports System**: Generates and exports various reports

---

## 2. Level 1 DFD - System Decomposition

```
                    Student Information System - Level 1 DFD

    ┌─────────────┐     Login Request      ┌─────────────────────┐
    │   STUDENT   │──────────────────────►│  1. Authentication │
    │             │◄──────────────────────│     & Authorization │
    └─────────────┘     Access Token      └─────────────────────┘
           │                                         │
           │ Profile Data                           │ User Data
           ▼                                         ▼
    ┌─────────────────────┐                ┌─────────────────┐
    │  2. Student Profile │                │   D1: USERS     │
    │     Management      │◄──────────────►│                 │
    └─────────────────────┘   User Info    └─────────────────┘
           │                                         │
           │ Student Data                           │
           ▼                                         ▼
    ┌─────────────────┐                    ┌─────────────────┐
    │  D2: STUDENTS   │                    │  D3: COURSES    │
    │                 │                    │                 │
    └─────────────────┘                    └─────────────────┘
           ▲                                         ▲
           │ Student Info                           │ Course Info
           │                                         │
    ┌─────────────────────┐     Enrollment     ┌─────────────────────┐
    │  3. Course          │◄──────────────────►│  4. Enrollment      │
    │     Management      │     Data           │     Management      │
    └─────────────────────┘                    └─────────────────────┘
           ▲                                         │
           │ Course Data                           │ Enrollment Data
           │                                         ▼
    ┌─────────────┐                        ┌─────────────────┐
    │   FACULTY   │                        │ D4: ENROLLMENT  │
    │             │                        │                 │
    └─────────────┘                        └─────────────────┘
           │                                         │
           │ Attendance Data                       │ Student-Course Data
           ▼                                         ▼
    ┌─────────────────────┐                ┌─────────────────────┐
    │  5. Attendance      │◄──────────────►│  6. Grade           │
    │     Management      │  Student List  │     Management      │
    └─────────────────────┘                └─────────────────────┘
           │                                         │
           │ Attendance Records                    │ Grade Records
           ▼                                         ▼
    ┌─────────────────┐                    ┌─────────────────┐
    │ D5: ATTENDANCE  │                    │  D6: GRADES     │
    │                 │                    │                 │
    └─────────────────┘                    └─────────────────┘
           │                                         │
           │ Attendance Data                       │ Grade Data
           │                                         │
           └─────────────────┬─────────────────────┘
                             │
                             ▼
                    ┌─────────────────────┐
                    │  7. Reporting       │
                    │     System          │
                    └─────────────────────┘
                             │
                             │ Reports
                             ▼
                    ┌─────────────────┐
                    │   ADMIN STAFF   │
                    │                 │
                    └─────────────────┘
```

**Processes:**
1. **Authentication & Authorization**: User login and access control
2. **Student Profile Management**: Manage student personal and academic data
3. **Course Management**: Create and manage course information
4. **Enrollment Management**: Handle student course enrollments
5. **Attendance Management**: Track and manage student attendance
6. **Grade Management**: Record and calculate student grades
7. **Reporting System**: Generate various reports and analytics

**Data Stores:**
- **D1: USERS**: User authentication and role information
- **D2: STUDENTS**: Student profile and academic data
- **D3: COURSES**: Course information and metadata
- **D4: ENROLLMENT**: Student-course enrollment relationships
- **D5: ATTENDANCE**: Daily attendance records
- **D6: GRADES**: Assessment grades and calculations

---

## 3. Level 2 DFD - Attendance Management Detailed

```
                    Attendance Management - Level 2 DFD

    ┌─────────────┐    Course Selection    ┌─────────────────────┐
    │   FACULTY   │──────────────────────►│ 5.1 Select Course  │
    │             │                        │     & Date         │
    └─────────────┘                        └─────────────────────┘
                                                    │
                                                    │ Course ID, Date
                                                    ▼
                                           ┌─────────────────────┐
                                           │ 5.2 Retrieve       │◄─────────┐
                                           │     Enrolled        │          │
                                           │     Students        │          │
                                           └─────────────────────┘          │
                                                    │                       │
                                                    │ Student List          │ Enrollment Data
                                                    ▼                       │
    ┌─────────────┐    Attendance Data     ┌─────────────────────┐          │
    │   FACULTY   │──────────────────────►│ 5.3 Mark           │          │
    │             │                        │     Attendance      │          │
    └─────────────┘                        └─────────────────────┘          │
                                                    │                       │
                                                    │ Attendance Records    │
                                                    ▼                       │
                                           ┌─────────────────────┐          │
                                           │ 5.4 Validate &     │          │
                                           │     Save Attendance │          │
                                           └─────────────────────┘          │
                                                    │                       │
                                                    │ Validated Records     │
                                                    ▼                       │
                                           ┌─────────────────┐              │
                                           │ D5: ATTENDANCE  │              │
                                           │                 │              │
                                           └─────────────────┘              │
                                                    │                       │
                                                    │ Attendance Data       │
                                                    ▼                       │
                                           ┌─────────────────────┐          │
                                           │ 5.5 Calculate      │          │
                                           │     Attendance      │          │
                                           │     Percentage      │          │
                                           └─────────────────────┘          │
                                                    │                       │
                                                    │ Percentage Data       │
                                                    ▼                       │
    ┌─────────────┐    Low Attendance      ┌─────────────────────┐          │
    │   STUDENT   │◄──────────────────────│ 5.6 Generate       │          │
    │             │      Alert             │     Alerts         │          │
    └─────────────┘                        └─────────────────────┘          │
                                                                            │
                                           ┌─────────────────┐              │
                                           │ D4: ENROLLMENT  │──────────────┘
                                           │                 │
                                           └─────────────────┘
```

---

## 4. Level 2 DFD - Grade Management Detailed

```
                    Grade Management - Level 2 DFD

    ┌─────────────┐    Assessment Info     ┌─────────────────────┐
    │   FACULTY   │──────────────────────►│ 6.1 Create         │
    │             │                        │     Assessment      │
    └─────────────┘                        └─────────────────────┘
                                                    │
                                                    │ Assessment Data
                                                    ▼
                                           ┌─────────────────┐
                                           │ D7: ASSESSMENTS │
                                           │                 │
                                           └─────────────────┘
                                                    │
                                                    │ Assessment Info
                                                    ▼
    ┌─────────────┐    Grade Data          ┌─────────────────────┐
    │   FACULTY   │──────────────────────►│ 6.2 Enter          │◄─────────┐
    │             │                        │     Student Grades  │          │
    └─────────────┘                        └─────────────────────┘          │
                                                    │                       │
                                                    │ Raw Grades            │ Student List
                                                    ▼                       │
                                           ┌─────────────────────┐          │
                                           │ 6.3 Validate       │          │
                                           │     & Calculate     │          │
                                           │     Grade Points    │          │
                                           └─────────────────────┘          │
                                                    │                       │
                                                    │ Processed Grades      │
                                                    ▼                       │
                                           ┌─────────────────┐              │
                                           │  D6: GRADES     │              │
                                           │                 │              │
                                           └─────────────────┘              │
                                                    │                       │
                                                    │ Grade Data            │
                                                    ▼                       │
                                           ┌─────────────────────┐          │
                                           │ 6.4 Calculate      │          │
                                           │     Course Grade    │          │
                                           │     & GPA           │          │
                                           └─────────────────────┘          │
                                                    │                       │
                                                    │ Calculated GPA        │
                                                    ▼                       │
    ┌─────────────┐    Grade Report        ┌─────────────────────┐          │
    │   STUDENT   │◄──────────────────────│ 6.5 Generate       │          │
    │             │                        │     Transcript     │          │
    └─────────────┘                        └─────────────────────┘          │
                                                                            │
                                           ┌─────────────────┐              │
                                           │ D4: ENROLLMENT  │──────────────┘
                                           │                 │
                                           └─────────────────┘
```

---

## 5. Data Dictionary

### 5.1 Data Flows

| Data Flow | Description | Composition |
|-----------|-------------|-------------|
| Login Request | User authentication data | username + password + role |
| Access Token | Authentication confirmation | user_id + role + permissions |
| Profile Data | Student personal information | name + contact + address + photo |
| Course Data | Course information | course_code + name + credits + description |
| Attendance Data | Daily attendance records | student_id + course_id + date + status |
| Grade Data | Assessment grades | student_id + assessment_id + marks + grade |
| Enrollment Data | Course enrollment info | student_id + course_id + enrollment_date |
| Reports | Generated system reports | report_type + data + format |

### 5.2 Data Stores

| Data Store | Description | Key Fields |
|------------|-------------|------------|
| D1: USERS | User authentication data | user_id, username, password_hash, role |
| D2: STUDENTS | Student profile information | student_id, roll_number, name, program |
| D3: COURSES | Course catalog data | course_id, course_code, name, credits |
| D4: ENROLLMENT | Student-course relationships | enrollment_id, student_id, course_id |
| D5: ATTENDANCE | Daily attendance records | attendance_id, student_id, course_id, date |
| D6: GRADES | Assessment grades | grade_id, student_id, assessment_id, marks |
| D7: ASSESSMENTS | Course assessments | assessment_id, course_id, name, max_marks |

### 5.3 Processes

| Process | Description | Inputs | Outputs |
|---------|-------------|--------|---------|
| 1. Authentication | User login validation | Login Request | Access Token |
| 2. Student Profile | Manage student data | Profile Data | Updated Profile |
| 3. Course Management | Manage course catalog | Course Data | Course Info |
| 4. Enrollment | Handle course enrollment | Enrollment Request | Enrollment Confirmation |
| 5. Attendance | Track student attendance | Attendance Data | Attendance Records |
| 6. Grade Management | Manage student grades | Grade Data | Calculated Grades |
| 7. Reporting | Generate system reports | Report Parameters | Generated Reports |

---

## 6. Data Flow Rules and Constraints

### 6.1 Authentication Rules
- All system access requires valid authentication
- Role-based access control enforced at all levels
- Session timeout after 30 minutes of inactivity

### 6.2 Data Validation Rules
- All input data validated before processing
- Foreign key constraints enforced
- Business rules applied during data entry

### 6.3 Data Flow Constraints
- Students can only access their own data
- Faculty can only access assigned course data
- Admin staff have full system access
- All data modifications logged for audit

### 6.4 Processing Rules
- Attendance can only be marked by assigned faculty
- Grades can only be entered by course instructors
- GPA calculations updated automatically
- Reports generated based on user permissions

---

## 7. Error Handling and Exception Flows

### 7.1 Authentication Errors
- Invalid credentials → Error message + Login retry
- Session timeout → Redirect to login page
- Insufficient permissions → Access denied message

### 7.2 Data Entry Errors
- Invalid data format → Validation error message
- Duplicate entries → Conflict resolution dialog
- Missing required fields → Field highlighting + error message

### 7.3 System Errors
- Database connection failure → Error page + retry option
- Server timeout → Loading indicator + automatic retry
- Data corruption → Error log + admin notification

---

## 8. Performance Considerations

### 8.1 Data Flow Optimization
- Minimize data transfers between processes
- Use caching for frequently accessed data
- Implement lazy loading for large datasets

### 8.2 Process Optimization
- Batch processing for bulk operations
- Asynchronous processing for reports
- Database query optimization

### 8.3 Scalability Considerations
- Horizontal scaling for high-load processes
- Database partitioning for large tables
- Load balancing for concurrent users

---

**Document Information**:
- **Author**: [Systems Analyst Name]
- **Reviewers**: [Technical Lead, Database Designer]
- **Last Updated**: August 2, 2025
- **Version**: 1.0
