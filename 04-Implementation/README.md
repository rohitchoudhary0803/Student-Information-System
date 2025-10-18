# Student Information System (SIS) - IIIT Kalyani

A comprehensive Student Information System developed following the Software Development Life Cycle (SDLC) framework using Django and Bootstrap.

## 🎯 Project Overview

This Student Information System is designed for IIIT Kalyani to manage student profiles, attendance tracking, academic records, course management, grading, and reporting. The project follows the complete SDLC methodology with proper documentation, design, implementation, testing, and deployment phases.

## 🏗️ Architecture

- **Backend Framework**: Django 5.0.3 (Python)
- **Database**: SQLite (Development) / PostgreSQL (Production)
- **Frontend**: Bootstrap 5.3 with Django Templates
- **Authentication**: Django's built-in authentication with custom User model
- **Design Pattern**: Model-View-Template (MVT) Architecture

## 📋 Features

### 🔐 Authentication & Authorization
- Role-based access control (Student, Faculty, Admin, System Administrator)
- Secure login/logout functionality
- Password change functionality
- User profile management

### 👨‍🎓 Student Management
- Student registration and profile management
- Academic record tracking
- Course enrollment management
- Transcript generation

### 👩‍🏫 Faculty Management
- Faculty profile management
- Course assignment tracking
- Department-wise organization
- Qualification and specialization tracking

### 📚 Course Management
- Course catalog management
- Prerequisites handling
- Faculty assignments
- Assessment management
- Enrollment capacity tracking

### 📅 Attendance System
- Daily attendance marking
- Attendance summary calculations
- Low attendance alerts
- Attendance reports

### 🎯 Grading System
- Assessment grade entry
- GPA calculations (Semester & Cumulative)
- Grade point system
- Academic performance tracking

### 📊 Reporting
- Student performance reports
- Attendance reports
- Academic analytics
- Administrative dashboards

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### Installation Steps

1. **Clone the Repository**
   ```bash
   git clone <repository-url>
   cd Student-Information-System/04-Implementation
   ```

2. **Create Virtual Environment** (Recommended)
   ```bash
   python -m venv venv
   # On Windows
   venv\Scripts\activate
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Database Setup**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create Superuser**
   ```bash
   python manage.py createsuperuser
   ```

6. **Collect Static Files**
   ```bash
   python manage.py collectstatic
   ```

7. **Run Development Server**
   ```bash
   python manage.py runserver
   ```

8. **Access the Application**
   - Main Application: http://127.0.0.1:8000/
   - Admin Panel: http://127.0.0.1:8000/admin/

## 📦 Dependencies

```
Django==5.0.3
Pillow==10.2.0
django-crispy-forms==2.1
crispy-bootstrap5==2024.2
django-extensions==3.2.3
```

## 🏢 Project Structure

```
Student-Information-System/
├── 01-Feasibility-Study/
│   ├── Feasibility-Report.md
│   ├── Risk-Register.md
│   └── Project-Charter.md
├── 02-Requirements-Analysis/
│   ├── Software-Requirements-Specification.md
│   ├── Use-Case-Diagrams.md
│   └── Requirements-Traceability-Matrix.md
├── 03-System-Design/
│   ├── ER-Diagram.md
│   ├── Data-Flow-Diagrams.md
│   └── Architectural-Diagram.md
└── 04-Implementation/
    ├── accounts/          # User authentication & profiles
    ├── students/          # Student & faculty management
    ├── courses/           # Course management
    ├── attendance/        # Attendance tracking
    ├── grades/            # Grading system
    ├── reports/           # Report generation
    ├── templates/         # HTML templates
    ├── static/            # Static files (CSS, JS, Images)
    └── manage.py          # Django management script
```

## 🎭 User Roles & Permissions

### 👨‍🎓 Student
- View personal profile and academic records
- Enroll in courses
- View attendance and grades
- Generate transcript
- Access dashboard with academic summary

### 👩‍🏫 Faculty
- Manage assigned courses
- Mark student attendance
- Enter grades for assessments
- View student lists and performance
- Access course-specific dashboards

### 🏛️ Admin Staff
- Manage student and faculty profiles
- Oversee course management
- Generate administrative reports
- Monitor system usage
- Access comprehensive dashboards

### ⚙️ System Administrator
- Full system access
- User management
- System configuration
- Database administration
- Security management

## 🔧 Configuration

### Settings Configuration
Key settings in `settings.py`:
- Database configuration
- Static files setup
- Media files handling
- Authentication settings
- Installed apps configuration

### Environment Variables
Create a `.env` file for production:
```
DEBUG=False
SECRET_KEY=your-secret-key
DATABASE_URL=your-database-url
ALLOWED_HOSTS=your-domain.com
```

## 🧪 Testing

Run the test suite:
```bash
python manage.py test
```

## 📈 Development Workflow

1. **Planning Phase**: Requirements analysis and system design
2. **Development Phase**: Model creation, view implementation, template design
3. **Testing Phase**: Unit tests, integration tests, user acceptance testing
4. **Deployment Phase**: Production setup and deployment
5. **Maintenance Phase**: Bug fixes, feature updates, performance optimization

## 🚀 Deployment

### Production Deployment Steps

1. **Environment Setup**
   ```bash
   pip install gunicorn
   pip install psycopg2-binary  # For PostgreSQL
   ```

2. **Database Migration**
   ```bash
   python manage.py migrate --settings=settings.production
   ```

3. **Static Files Collection**
   ```bash
   python manage.py collectstatic --settings=settings.production
   ```

4. **Run with Gunicorn**
   ```bash
   gunicorn student_information_system.wsgi:application
   ```

## 📊 Database Schema

The system uses the following main models:
- **User**: Extended Django user with role-based access
- **Student**: Student profile and academic information
- **Faculty**: Faculty profile and department information
- **Course**: Course catalog and management
- **Enrollment**: Student course enrollments
- **Attendance**: Daily attendance records
- **Grade**: Assessment grades and GPA calculations

## 🔒 Security Features

- CSRF protection enabled
- SQL injection prevention
- XSS protection
- Secure password hashing
- Session management
- Role-based access control

## 📞 Support & Maintenance

For technical support or bug reports:
- Check the documentation in respective SDLC phase folders
- Review the Requirements Traceability Matrix
- Consult the System Design documents

## 🏆 SDLC Compliance

This project follows the complete Software Development Life Cycle:
- ✅ Feasibility Study completed
- ✅ Requirements Analysis completed
- ✅ System Design completed
- ✅ Implementation in progress
- ⏳ Testing phase (upcoming)
- ⏳ Deployment phase (upcoming)
- ⏳ Maintenance phase (upcoming)

## 📝 License

This project is developed as an academic exercise following SDLC best practices.

## 🤝 Contributing

1. Follow the established SDLC framework
2. Update relevant documentation
3. Maintain code quality standards
4. Test thoroughly before deployment

---

**Developed by**: SDLC Framework Implementation Team  
**Institution**: IIIT Kalyani  
**Version**: 1.0.0  
**Last Updated**: February 2025
