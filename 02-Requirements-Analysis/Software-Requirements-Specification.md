# Software Requirements Specification (SRS)
## Student Information System

**Project**: Student Information System (SIS)  
**Organization**: IIIT Kalyani  
**Document Version**: 1.0  
**Date**: August 2, 2025  

---

## Table of Contents
1. [Introduction](#1-introduction)
2. [Overall Description](#2-overall-description)
3. [System Features](#3-system-features)
4. [External Interface Requirements](#4-external-interface-requirements)
5. [Non-Functional Requirements](#5-non-functional-requirements)
6. [Other Requirements](#6-other-requirements)

---

## 1. Introduction

### 1.1 Purpose
This Software Requirements Specification (SRS) describes the functional and non-functional requirements for the Student Information System (SIS) to be developed for IIIT Kalyani. The system will manage student profiles, attendance tracking, and academic records.

### 1.2 Document Conventions
- **Shall**: Mandatory requirement
- **Should**: Desirable requirement
- **May**: Optional requirement
- **User**: Any person interacting with the system
- **Admin**: System administrator with full privileges

### 1.3 Intended Audience
- Development Team
- Project Stakeholders
- System Administrators
- End Users (Students, Faculty, Staff)

### 1.4 Project Scope
The SIS will provide a centralized platform for managing student information, course enrollment, attendance tracking, and academic records for IIIT Kalyani.

---

## 2. Overall Description

### 2.1 Product Perspective
The Student Information System is a new, self-contained web application that will replace manual student data management processes. It will operate independently without integration to existing systems.

### 2.2 Product Functions
- **User Management**: Authentication and authorization
- **Student Profile Management**: Personal and academic information
- **Course Management**: Course creation and enrollment
- **Attendance Tracking**: Mark and monitor attendance
- **Grade Management**: Record and calculate academic performance
- **Reporting**: Generate various academic and administrative reports

### 2.3 User Classes and Characteristics
| User Type | Description | Technical Expertise | Frequency of Use |
|-----------|-------------|-------------------|------------------|
| **Students** | Enrolled students accessing their information | Low to Medium | Daily |
| **Faculty** | Teaching staff managing courses and grades | Medium | Daily |
| **Admin Staff** | Administrative personnel managing system | Medium to High | Daily |
| **System Admin** | IT personnel maintaining the system | High | Weekly |

### 2.4 Operating Environment
- **Client-side**: Web browsers (Chrome, Firefox, Safari, Edge)
- **Server-side**: Python 3.8+, Django 4.x
- **Database**: SQLite (development), PostgreSQL (production ready)
- **Operating System**: Cross-platform (Windows, macOS, Linux)

### 2.5 Design and Implementation Constraints
- Must use Django framework with Python
- Must use SQLite for database
- Must use Bootstrap for responsive design
- Must be deployable on cloud platforms
- Must follow web accessibility standards

### 2.6 Assumptions and Dependencies
- Users have basic computer literacy
- Reliable internet connection available
- Modern web browsers are used
- Basic IT support available for deployment

---

## 3. System Features

### 3.1 User Authentication and Authorization

#### 3.1.1 Description
The system shall provide secure user authentication and role-based authorization.

#### 3.1.2 Functional Requirements
- **REQ-AUTH-001**: The system shall allow users to log in with username and password
- **REQ-AUTH-002**: The system shall support role-based access control (Student, Faculty, Admin)
- **REQ-AUTH-003**: The system shall automatically log out users after 30 minutes of inactivity
- **REQ-AUTH-004**: The system shall allow password reset functionality
- **REQ-AUTH-005**: The system shall enforce strong password policies

#### 3.1.3 Priority: High

### 3.2 Student Profile Management

#### 3.2.1 Description
The system shall manage comprehensive student profiles including personal and academic information.

#### 3.2.2 Functional Requirements
- **REQ-STU-001**: The system shall allow creation of new student profiles
- **REQ-STU-002**: The system shall store student personal information (name, contact, address)
- **REQ-STU-003**: The system shall store academic information (student ID, program, year)
- **REQ-STU-004**: The system shall allow students to update their contact information
- **REQ-STU-005**: The system shall allow admin to update all student information
- **REQ-STU-006**: The system shall support student photo upload
- **REQ-STU-007**: The system shall generate unique student IDs automatically

#### 3.2.3 Priority: High

### 3.3 Course Management

#### 3.3.1 Description
The system shall manage course information and student enrollment.

#### 3.3.2 Functional Requirements
- **REQ-CRS-001**: The system shall allow creation of course records
- **REQ-CRS-002**: The system shall store course information (code, name, credits, description)
- **REQ-CRS-003**: The system shall allow faculty assignment to courses
- **REQ-CRS-004**: The system shall support student enrollment in courses
- **REQ-CRS-005**: The system shall enforce enrollment capacity limits
- **REQ-CRS-006**: The system shall support prerequisite checking
- **REQ-CRS-007**: The system shall allow course schedule management

#### 3.3.3 Priority: High

### 3.4 Attendance Management

#### 3.4.1 Description
The system shall track and manage student attendance for all courses.

#### 3.4.2 Functional Requirements
- **REQ-ATT-001**: The system shall allow faculty to mark student attendance
- **REQ-ATT-002**: The system shall support bulk attendance marking
- **REQ-ATT-003**: The system shall calculate attendance percentages
- **REQ-ATT-004**: The system shall generate attendance reports
- **REQ-ATT-005**: The system shall send attendance alerts for low attendance
- **REQ-ATT-006**: The system shall support attendance modification with audit trail
- **REQ-ATT-007**: The system shall display attendance calendar view

#### 3.4.3 Priority: High

### 3.5 Grade Management

#### 3.5.1 Description
The system shall manage student grades and academic performance.

#### 3.5.2 Functional Requirements
- **REQ-GRD-001**: The system shall allow faculty to enter student grades
- **REQ-GRD-002**: The system shall support multiple assessment types (assignments, exams, projects)
- **REQ-GRD-003**: The system shall calculate course grades automatically
- **REQ-GRD-004**: The system shall calculate GPA and CGPA
- **REQ-GRD-005**: The system shall generate transcripts
- **REQ-GRD-006**: The system shall support grade modification with approval workflow
- **REQ-GRD-007**: The system shall maintain grade history

#### 3.5.3 Priority: High

### 3.6 Reporting System

#### 3.6.1 Description
The system shall generate various reports for different stakeholders.

#### 3.6.2 Functional Requirements
- **REQ-RPT-001**: The system shall generate student academic reports
- **REQ-RPT-002**: The system shall generate attendance summary reports
- **REQ-RPT-003**: The system shall generate course enrollment reports
- **REQ-RPT-004**: The system shall generate faculty workload reports
- **REQ-RPT-005**: The system shall support report export (PDF, Excel)
- **REQ-RPT-006**: The system shall allow custom date range selection
- **REQ-RPT-007**: The system shall provide dashboard with key metrics

#### 3.6.3 Priority: Medium

### 3.7 System Administration

#### 3.7.1 Description
The system shall provide administrative functions for system management.

#### 3.7.2 Functional Requirements
- **REQ-ADM-001**: The system shall provide user management interface
- **REQ-ADM-002**: The system shall support bulk data import/export
- **REQ-ADM-003**: The system shall provide system configuration options
- **REQ-ADM-004**: The system shall maintain audit logs
- **REQ-ADM-005**: The system shall support database backup/restore
- **REQ-ADM-006**: The system shall provide system health monitoring

#### 3.7.3 Priority: Medium

---

## 4. External Interface Requirements

### 4.1 User Interfaces
- **UI-001**: The system shall provide a responsive web interface
- **UI-002**: The system shall be compatible with major web browsers
- **UI-003**: The system shall follow accessibility guidelines (WCAG 2.1)
- **UI-004**: The system shall provide intuitive navigation
- **UI-005**: The system shall support mobile devices

### 4.2 Hardware Interfaces
- **HW-001**: The system shall run on standard web servers
- **HW-002**: The system shall support standard input devices (keyboard, mouse, touch)

### 4.3 Software Interfaces
- **SW-001**: The system shall use Django web framework
- **SW-002**: The system shall use SQLite database
- **SW-003**: The system shall use Bootstrap CSS framework
- **SW-004**: The system shall support standard web protocols (HTTP/HTTPS)

### 4.4 Communication Interfaces
- **COM-001**: The system shall communicate via HTTP/HTTPS protocols
- **COM-002**: The system shall support email notifications
- **COM-003**: The system shall use RESTful API design principles

---

## 5. Non-Functional Requirements

### 5.1 Performance Requirements
- **PERF-001**: The system shall load pages within 3 seconds
- **PERF-002**: The system shall support 100 concurrent users
- **PERF-003**: The system shall have 99% uptime availability
- **PERF-004**: The system shall handle 1000 student records efficiently

### 5.2 Security Requirements
- **SEC-001**: The system shall encrypt all data transmissions
- **SEC-002**: The system shall store passwords using secure hashing
- **SEC-003**: The system shall implement session management
- **SEC-004**: The system shall prevent SQL injection attacks
- **SEC-005**: The system shall implement input validation
- **SEC-006**: The system shall maintain audit trails

### 5.3 Usability Requirements
- **USA-001**: The system shall be learnable within 2 hours for new users
- **USA-002**: The system shall provide helpful error messages
- **USA-003**: The system shall support keyboard navigation
- **USA-004**: The system shall provide online help documentation

### 5.4 Reliability Requirements
- **REL-001**: The system shall have a Mean Time Between Failures (MTBF) of 720 hours
- **REL-002**: The system shall recover from failures within 5 minutes
- **REL-003**: The system shall maintain data integrity during failures

### 5.5 Availability Requirements
- **AVL-001**: The system shall be available 24/7 except for maintenance
- **AVL-002**: Planned maintenance shall not exceed 4 hours per month
- **AVL-003**: The system shall provide graceful degradation during high load

### 5.6 Maintainability Requirements
- **MNT-001**: The system shall be modular for easy maintenance
- **MNT-002**: The system shall provide comprehensive logging
- **MNT-003**: The system shall support automated testing
- **MNT-004**: The system shall follow coding standards

### 5.7 Portability Requirements
- **PRT-001**: The system shall be deployable on multiple operating systems
- **PRT-002**: The system shall be database-independent (with minimal changes)
- **PRT-003**: The system shall support cloud deployment

---

## 6. Other Requirements

### 6.1 Legal Requirements
- **LEG-001**: The system shall comply with data protection regulations
- **LEG-002**: The system shall maintain student privacy
- **LEG-003**: The system shall support data retention policies

### 6.2 Standards Compliance
- **STD-001**: The system shall follow web accessibility standards
- **STD-002**: The system shall use standard web technologies
- **STD-003**: The system shall follow security best practices

### 6.3 Business Rules
- **BUS-001**: Student IDs shall be unique across the system
- **BUS-002**: Attendance below 75% shall trigger alerts
- **BUS-003**: Grade modifications shall require approval
- **BUS-004**: Only enrolled students can have attendance marked

---

## Appendices

### Appendix A: Glossary
- **CGPA**: Cumulative Grade Point Average
- **GPA**: Grade Point Average
- **SIS**: Student Information System
- **WCAG**: Web Content Accessibility Guidelines

### Appendix B: Requirements Traceability
[To be completed in separate RTM document]

---

**Document Information**:
- **Author**: [Requirements Analyst Name]
- **Reviewers**: [Stakeholder Names]
- **Approval**: [Project Sponsor Name]
- **Last Modified**: August 2, 2025
- **Version**: 1.0
