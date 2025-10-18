# Use Case Diagrams - Student Information System

**Project**: Student Information System (SIS)  
**Date**: August 2, 2025  
**Version**: 1.0  

## Overview
This document contains the use case diagrams for the Student Information System, showing the interactions between different actors and the system functionalities.

---

## 1. System Actors

### Primary Actors
- **Student**: Enrolled students who access their academic information
- **Faculty**: Teaching staff who manage courses, attendance, and grades
- **Admin Staff**: Administrative personnel who manage student records and system data
- **System Administrator**: IT personnel who maintain and configure the system

### Secondary Actors
- **Email System**: External system for sending notifications
- **Report Generator**: System component for generating reports

---

## 2. High-Level Use Case Diagram

```
                    Student Information System
    ┌─────────────────────────────────────────────────────────────┐
    │                                                             │
    │  ┌─────────────────┐    ┌─────────────────┐                │
    │  │   View Profile  │    │  View Grades    │                │
    │  └─────────────────┘    └─────────────────┘                │
    │           │                       │                        │
    │  ┌─────────────────┐    ┌─────────────────┐                │
    │  │ Update Contact  │    │View Attendance  │                │
    │  │   Information   │    │                 │                │
    │  └─────────────────┘    └─────────────────┘                │
    │           │                       │                        │
Student ────────┼───────────────────────┼────────────────────────│
    │           │                       │                        │
    │  ┌─────────────────┐    ┌─────────────────┐                │
    │  │ View Schedule   │    │ View Transcript │                │
    │  └─────────────────┘    └─────────────────┘                │
    │                                                             │
    │  ┌─────────────────┐    ┌─────────────────┐                │
    │  │ Manage Courses  │    │ Mark Attendance │                │
    │  └─────────────────┘    └─────────────────┘                │
    │           │                       │                        │
Faculty ────────┼───────────────────────┼────────────────────────│
    │           │                       │                        │
    │  ┌─────────────────┐    ┌─────────────────┐                │
    │  │  Enter Grades   │    │Generate Reports │                │
    │  └─────────────────┘    └─────────────────┘                │
    │                                                             │
    │  ┌─────────────────┐    ┌─────────────────┐                │
    │  │Manage Students  │    │ Manage Users    │                │
    │  └─────────────────┘    └─────────────────┘                │
    │           │                       │                        │
Admin Staff ────┼───────────────────────┼────────────────────────│
    │           │                       │                        │
    │  ┌─────────────────┐    ┌─────────────────┐                │
    │  │  Bulk Import    │    │System Reports   │                │
    │  └─────────────────┘    └─────────────────┘                │
    │                                                             │
    │  ┌─────────────────┐    ┌─────────────────┐                │
    │  │System Config    │    │ Backup/Restore  │                │
    │  └─────────────────┘    └─────────────────┘                │
    │           │                       │                        │
System Admin ───┼───────────────────────┼────────────────────────│
    │           │                       │                        │
    │  ┌─────────────────┐    ┌─────────────────┐                │
    │  │Monitor System   │    │ Manage Security │                │
    │  └─────────────────┘    └─────────────────┘                │
    │                                                             │
    └─────────────────────────────────────────────────────────────┘
```

---

## 3. Detailed Use Cases

### 3.1 Student Use Cases

#### UC-001: Login to System
- **Actor**: Student
- **Description**: Student logs into the system using credentials
- **Preconditions**: Student has valid account
- **Main Flow**:
  1. Student enters username and password
  2. System validates credentials
  3. System grants access to student dashboard
- **Alternative Flow**: Invalid credentials - show error message
- **Postconditions**: Student is logged in and can access features

#### UC-002: View Student Profile
- **Actor**: Student
- **Description**: Student views their personal and academic information
- **Preconditions**: Student is logged in
- **Main Flow**:
  1. Student navigates to profile section
  2. System displays personal information
  3. System displays academic information
- **Postconditions**: Student profile information is displayed

#### UC-003: Update Contact Information
- **Actor**: Student
- **Description**: Student updates their contact details
- **Preconditions**: Student is logged in
- **Main Flow**:
  1. Student navigates to profile edit
  2. Student modifies contact information
  3. Student saves changes
  4. System validates and updates information
- **Postconditions**: Contact information is updated

#### UC-004: View Attendance
- **Actor**: Student
- **Description**: Student views attendance records for all courses
- **Preconditions**: Student is logged in and enrolled in courses
- **Main Flow**:
  1. Student navigates to attendance section
  2. System displays attendance summary
  3. Student can view detailed attendance per course
- **Postconditions**: Attendance information is displayed

#### UC-005: View Grades
- **Actor**: Student
- **Description**: Student views grades for all assessments
- **Preconditions**: Student is logged in and enrolled in courses
- **Main Flow**:
  1. Student navigates to grades section
  2. System displays current grades
  3. Student can view detailed grade breakdown
- **Postconditions**: Grade information is displayed

### 3.2 Faculty Use Cases

#### UC-006: Manage Course
- **Actor**: Faculty
- **Description**: Faculty creates and manages course information
- **Preconditions**: Faculty is logged in and authorized
- **Main Flow**:
  1. Faculty navigates to course management
  2. Faculty creates/edits course details
  3. Faculty saves course information
  4. System updates course database
- **Postconditions**: Course information is updated

#### UC-007: Mark Attendance
- **Actor**: Faculty
- **Description**: Faculty marks student attendance for classes
- **Preconditions**: Faculty is logged in and assigned to course
- **Main Flow**:
  1. Faculty selects course and date
  2. System displays enrolled student list
  3. Faculty marks attendance for each student
  4. Faculty submits attendance
  5. System saves attendance records
- **Postconditions**: Attendance is recorded

#### UC-008: Enter Grades
- **Actor**: Faculty
- **Description**: Faculty enters grades for student assessments
- **Preconditions**: Faculty is logged in and assigned to course
- **Main Flow**:
  1. Faculty selects course and assessment
  2. System displays enrolled student list
  3. Faculty enters grades for each student
  4. Faculty submits grades
  5. System calculates and saves grades
- **Postconditions**: Grades are recorded and calculated

#### UC-009: Generate Faculty Reports
- **Actor**: Faculty
- **Description**: Faculty generates reports for their courses
- **Preconditions**: Faculty is logged in
- **Main Flow**:
  1. Faculty navigates to reports section
  2. Faculty selects report type and parameters
  3. System generates report
  4. Faculty views/downloads report
- **Postconditions**: Report is generated and available

### 3.3 Admin Staff Use Cases

#### UC-010: Manage Student Records
- **Actor**: Admin Staff
- **Description**: Admin creates and manages student profiles
- **Preconditions**: Admin is logged in and authorized
- **Main Flow**:
  1. Admin navigates to student management
  2. Admin creates/edits student information
  3. Admin saves student record
  4. System updates student database
- **Postconditions**: Student record is updated

#### UC-011: Manage User Accounts
- **Actor**: Admin Staff
- **Description**: Admin manages user accounts and permissions
- **Preconditions**: Admin is logged in and authorized
- **Main Flow**:
  1. Admin navigates to user management
  2. Admin creates/modifies user accounts
  3. Admin assigns roles and permissions
  4. System updates user database
- **Postconditions**: User accounts are updated

#### UC-012: Bulk Data Import
- **Actor**: Admin Staff
- **Description**: Admin imports large datasets into the system
- **Preconditions**: Admin is logged in and has import file
- **Main Flow**:
  1. Admin navigates to import section
  2. Admin selects import file
  3. System validates data format
  4. System imports data
  5. System provides import summary
- **Postconditions**: Data is imported into system

#### UC-013: Generate System Reports
- **Actor**: Admin Staff
- **Description**: Admin generates administrative reports
- **Preconditions**: Admin is logged in
- **Main Flow**:
  1. Admin navigates to reports section
  2. Admin selects report type and filters
  3. System generates comprehensive report
  4. Admin views/exports report
- **Postconditions**: System report is generated

### 3.4 System Administrator Use Cases

#### UC-014: System Configuration
- **Actor**: System Administrator
- **Description**: Admin configures system settings and parameters
- **Preconditions**: System Admin is logged in
- **Main Flow**:
  1. System Admin accesses configuration panel
  2. System Admin modifies system settings
  3. System Admin saves configuration
  4. System applies new settings
- **Postconditions**: System configuration is updated

#### UC-015: Backup and Restore
- **Actor**: System Administrator
- **Description**: Admin performs system backup and restore operations
- **Preconditions**: System Admin is logged in
- **Main Flow**:
  1. System Admin navigates to backup section
  2. System Admin initiates backup/restore
  3. System performs operation
  4. System provides operation status
- **Postconditions**: Backup/restore operation is completed

#### UC-016: Monitor System Health
- **Actor**: System Administrator
- **Description**: Admin monitors system performance and health
- **Preconditions**: System Admin is logged in
- **Main Flow**:
  1. System Admin accesses monitoring dashboard
  2. System displays performance metrics
  3. System Admin reviews system status
  4. System Admin takes corrective actions if needed
- **Postconditions**: System health is monitored

---

## 4. Use Case Relationships

### 4.1 Include Relationships
- All use cases **include** "Authenticate User"
- "View Grades" **includes** "Calculate GPA"
- "Mark Attendance" **includes** "Validate Student Enrollment"
- "Generate Reports" **includes** "Export Data"

### 4.2 Extend Relationships
- "Login to System" **extends** "Reset Password"
- "View Attendance" **extends** "Send Low Attendance Alert"
- "Enter Grades" **extends** "Send Grade Notification"

### 4.3 Generalization Relationships
- "Generate Faculty Reports" and "Generate System Reports" **generalize** "Generate Reports"
- "Manage Students" and "Manage Users" **generalize** "Manage Records"

---

## 5. Use Case Priority Matrix

| Use Case | Priority | Complexity | Risk |
|----------|----------|------------|------|
| UC-001: Login to System | High | Low | Low |
| UC-002: View Student Profile | High | Low | Low |
| UC-003: Update Contact Information | Medium | Low | Low |
| UC-004: View Attendance | High | Medium | Medium |
| UC-005: View Grades | High | Medium | Medium |
| UC-006: Manage Course | High | Medium | Medium |
| UC-007: Mark Attendance | High | High | High |
| UC-008: Enter Grades | High | High | High |
| UC-009: Generate Faculty Reports | Medium | Medium | Medium |
| UC-010: Manage Student Records | High | Medium | Medium |
| UC-011: Manage User Accounts | High | Medium | High |
| UC-012: Bulk Data Import | Low | High | High |
| UC-013: Generate System Reports | Medium | Medium | Medium |
| UC-014: System Configuration | Medium | High | High |
| UC-015: Backup and Restore | Low | High | High |
| UC-016: Monitor System Health | Low | Medium | Medium |

---

**Document Information**:
- **Author**: [Business Analyst Name]
- **Reviewers**: [Stakeholder Names]
- **Last Modified**: August 2, 2025
- **Version**: 1.0
