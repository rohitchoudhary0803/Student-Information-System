# Sample Test Cases - Student Information System

## Document Information
- **Project**: Student Information System - IIIT Kalyani
- **Version**: 1.0
- **Date**: February 2025
- **Test Environment**: Development/Testing

## 1. Authentication Module Test Cases

### Test Case AUTH-001: Valid User Login
**Test ID**: AUTH-001  
**Module**: Authentication  
**Priority**: High  
**Type**: Functional  

**Objective**: Verify that users can login with valid credentials

**Pre-conditions**:
- User account exists in the system
- User has valid username and password

**Test Steps**:
1. Navigate to login page (/)
2. Enter valid username in username field
3. Enter valid password in password field
4. Click "Login" button

**Expected Result**:
- User is redirected to dashboard
- Success message displayed
- User session is created
- Navigation shows user name and role

**Test Data**:
- Username: `admin`
- Password: `admin123`

---

### Test Case AUTH-002: Invalid Credentials Login
**Test ID**: AUTH-002  
**Module**: Authentication  
**Priority**: High  
**Type**: Negative Functional  

**Objective**: Verify system handles invalid login attempts correctly

**Pre-conditions**:
- User is on login page

**Test Steps**:
1. Navigate to login page (/)
2. Enter invalid username: `wronguser`
3. Enter invalid password: `wrongpass`
4. Click "Login" button

**Expected Result**:
- User remains on login page
- Error message displayed: "Please enter a correct username and password"
- No session created
- Login form is cleared

---

### Test Case AUTH-003: Role-Based Access Control
**Test ID**: AUTH-003  
**Module**: Authentication  
**Priority**: High  
**Type**: Security  

**Objective**: Verify users can only access features allowed for their role

**Pre-conditions**:
- Student user is logged in

**Test Steps**:
1. Login as student user
2. Attempt to access admin panel (/admin/)
3. Attempt to access faculty-only features
4. Verify accessible student features

**Expected Result**:
- Admin panel access denied (403 error)
- Faculty features show access denied
- Student features are accessible
- Navigation shows only student menu items

## 2. Student Management Test Cases

### Test Case STU-001: Student Profile Creation
**Test ID**: STU-001  
**Module**: Student Management  
**Priority**: High  
**Type**: Functional  

**Objective**: Verify admin can create new student profiles

**Pre-conditions**:
- Admin user is logged in
- Department and Program exist

**Test Steps**:
1. Navigate to Admin panel (/admin/)
2. Click on "Students" under Students section
3. Click "Add Student" button
4. Fill all required fields:
   - First Name: "John"
   - Last Name: "Doe"
   - Date of Birth: "2000-01-15"
   - Gender: "M"
   - Program: Select existing program
   - Year of Study: "1"
   - Admission Date: "2024-08-01"
5. Click "Save" button

**Expected Result**:
- Student profile created successfully
- Roll number auto-generated
- Student appears in student list
- Success message displayed

---

### Test Case STU-002: Roll Number Auto-Generation
**Test ID**: STU-002  
**Module**: Student Management  
**Priority**: High  
**Type**: Business Logic  

**Objective**: Verify roll numbers are generated automatically and uniquely

**Pre-conditions**:
- Program exists with code "CSE"
- Current year is 2025

**Test Steps**:
1. Create first student in CSE program
2. Create second student in CSE program
3. Verify roll number format
4. Verify uniqueness

**Expected Result**:
- First student gets roll number: CSE2025001
- Second student gets roll number: CSE2025002
- Roll numbers follow format: [PROGRAM_CODE][YEAR][SEQUENCE]
- All roll numbers are unique

## 3. Course Management Test Cases

### Test Case COU-001: Course Enrollment
**Test ID**: COU-001  
**Module**: Course Management  
**Priority**: High  
**Type**: Functional  

**Objective**: Verify students can enroll in available courses

**Pre-conditions**:
- Student is logged in
- Course exists with available capacity
- Student meets prerequisites

**Test Steps**:
1. Login as student
2. Navigate to Course Enrollment page
3. Select available course
4. Click "Enroll" button
5. Confirm enrollment

**Expected Result**:
- Enrollment record created
- Course appears in student's enrolled courses
- Available capacity decreases by 1
- Success message displayed

---

### Test Case COU-002: Enrollment Capacity Check
**Test ID**: COU-002  
**Module**: Course Management  
**Priority**: High  
**Type**: Business Logic  

**Objective**: Verify system prevents enrollment when course is full

**Pre-conditions**:
- Course exists with max capacity of 2
- Course already has 2 enrolled students

**Test Steps**:
1. Login as new student
2. Attempt to enroll in full course
3. Click "Enroll" button

**Expected Result**:
- Enrollment rejected
- Error message: "Course is full"
- No enrollment record created
- Course capacity remains unchanged

## 4. Attendance Module Test Cases

### Test Case ATT-001: Mark Attendance
**Test ID**: ATT-001  
**Module**: Attendance  
**Priority**: High  
**Type**: Functional  

**Objective**: Verify faculty can mark student attendance

**Pre-conditions**:
- Faculty is logged in
- Faculty is assigned to course
- Students are enrolled in course

**Test Steps**:
1. Login as faculty
2. Navigate to Mark Attendance page
3. Select course and date
4. Mark students as Present/Absent/Late
5. Submit attendance

**Expected Result**:
- Attendance records created for all students
- Attendance summary updated
- Success message displayed
- Records visible in attendance list

---

### Test Case ATT-002: Attendance Percentage Calculation
**Test ID**: ATT-002  
**Module**: Attendance  
**Priority**: High  
**Type**: Business Logic  

**Objective**: Verify attendance percentage is calculated correctly

**Pre-conditions**:
- Student has attendance records
- Total classes: 10
- Present: 8, Absent: 2

**Test Steps**:
1. View student attendance summary
2. Check calculated percentage
3. Verify calculation accuracy

**Expected Result**:
- Attendance percentage shows 80.0%
- Calculation: (8/10) * 100 = 80%
- Low attendance alert if < 75%

## 5. Grading Module Test Cases

### Test Case GRA-001: Grade Entry
**Test ID**: GRA-001  
**Module**: Grading  
**Priority**: High  
**Type**: Functional  

**Objective**: Verify faculty can enter grades for assessments

**Pre-conditions**:
- Faculty is logged in
- Assessment exists for course
- Students are enrolled

**Test Steps**:
1. Login as faculty
2. Navigate to Enter Grades page
3. Select assessment
4. Enter marks for students (0-100)
5. Submit grades

**Expected Result**:
- Grade records created
- Grade letters calculated (A, B, C, D, F)
- Grade points calculated (4.0 scale)
- GPA updated automatically

---

### Test Case GRA-002: GPA Calculation
**Test ID**: GRA-002  
**Module**: Grading  
**Priority**: High  
**Type**: Business Logic  

**Objective**: Verify GPA is calculated correctly

**Pre-conditions**:
- Student has completed courses with grades
- Course 1: 3 credits, Grade A (4.0 points)
- Course 2: 4 credits, Grade B (3.0 points)

**Test Steps**:
1. View student GPA report
2. Check semester GPA calculation
3. Verify cumulative GPA

**Expected Result**:
- Semester GPA = (3×4.0 + 4×3.0) / (3+4) = 24/7 = 3.43
- Cumulative GPA updated correctly
- GPA displayed with 2 decimal places

## 6. Performance Test Cases

### Test Case PERF-001: Page Load Time
**Test ID**: PERF-001  
**Module**: Performance  
**Priority**: Medium  
**Type**: Performance  

**Objective**: Verify page load times are acceptable

**Test Steps**:
1. Navigate to dashboard
2. Measure page load time
3. Navigate to student list (100+ records)
4. Measure load time

**Expected Result**:
- Dashboard loads in < 2 seconds
- Student list loads in < 3 seconds
- No timeout errors

---

### Test Case PERF-002: Concurrent User Load
**Test ID**: PERF-002  
**Module**: Performance  
**Priority**: Medium  
**Type**: Load Testing  

**Objective**: Verify system handles multiple concurrent users

**Test Steps**:
1. Simulate 50 concurrent users
2. Perform various operations
3. Monitor response times
4. Check for errors

**Expected Result**:
- System remains responsive
- No database connection errors
- Response time < 5 seconds under load

## 7. Security Test Cases

### Test Case SEC-001: SQL Injection Prevention
**Test ID**: SEC-001  
**Module**: Security  
**Priority**: High  
**Type**: Security  

**Objective**: Verify system prevents SQL injection attacks

**Test Steps**:
1. Navigate to login page
2. Enter SQL injection payload in username: `admin'; DROP TABLE students; --`
3. Enter any password
4. Submit form

**Expected Result**:
- Login fails safely
- No SQL commands executed
- Database remains intact
- Error logged

---

### Test Case SEC-002: Cross-Site Scripting (XSS) Prevention
**Test ID**: SEC-002  
**Module**: Security  
**Priority**: High  
**Type**: Security  

**Objective**: Verify system prevents XSS attacks

**Test Steps**:
1. Login as admin
2. Create student with malicious script in name: `<script>alert('XSS')</script>`
3. View student list
4. Check if script executes

**Expected Result**:
- Script does not execute
- Content is properly escaped
- No alert popup appears
- Data stored safely

## 8. Usability Test Cases

### Test Case USA-001: Navigation Usability
**Test ID**: USA-001  
**Module**: User Interface  
**Priority**: Medium  
**Type**: Usability  

**Objective**: Verify navigation is intuitive and user-friendly

**Test Steps**:
1. Login as different user types
2. Navigate through main features
3. Check menu organization
4. Verify breadcrumbs

**Expected Result**:
- Clear navigation structure
- Role-appropriate menu items
- Consistent layout across pages
- Easy to find common functions

---

### Test Case USA-002: Mobile Responsiveness
**Test ID**: USA-002  
**Module**: User Interface  
**Priority**: Medium  
**Type**: Compatibility  

**Objective**: Verify system works on mobile devices

**Test Steps**:
1. Access system on mobile browser
2. Test login functionality
3. Navigate dashboard
4. Check table responsiveness

**Expected Result**:
- Pages render correctly on mobile
- Touch interactions work properly
- Tables are scrollable/responsive
- Text is readable without zooming

## Test Execution Summary

### Test Metrics
- **Total Test Cases**: 20
- **High Priority**: 12
- **Medium Priority**: 6
- **Low Priority**: 2

### Coverage Areas
- **Functional Testing**: 70%
- **Security Testing**: 15%
- **Performance Testing**: 10%
- **Usability Testing**: 5%

### Expected Timeline
- **Test Case Execution**: 2 weeks
- **Bug Fixing**: 1 week
- **Regression Testing**: 1 week
- **Final Validation**: 3 days

---

**Document Status**: Ready for Execution  
**Prepared By**: QA Team  
**Reviewed By**: Development Team Lead
