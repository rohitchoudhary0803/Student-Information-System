# Student Information System

A comprehensive Student Information System built with Django that helps educational institutions manage student data, courses, attendance, and grades efficiently.

## Features

- User Authentication and Authorization
- Student Management
- Course Management
- Attendance Tracking
- Grade Management
- Report Generation

## Technologies Used

- Python 3.12
- Django 4.2.7
- SQLite Database
- Bootstrap 5
- Crispy Forms

## Installation

1. Clone the repository
```bash
git clone https://github.com/yourusername/Student-Information-System.git
cd Student-Information-System
```

2. Create a virtual environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows, use: venv\Scripts\activate
```

3. Install dependencies
```bash
pip install -r 04-Implementation/requirements.txt
```

4. Apply migrations
```bash
cd 04-Implementation
python manage.py migrate
```

5. Create a superuser
```bash
python manage.py createsuperuser
```

6. Run the development server
```bash
python manage.py runserver
```

Visit http://127.0.0.1:8000/ to access the application.

## Project Structure

- `accounts/`: User authentication and authorization
- `students/`: Student management functionality
- `courses/`: Course management functionality
- `attendance/`: Attendance tracking system
- `grades/`: Grade management system
- `reports/`: Report generation functionality

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request
