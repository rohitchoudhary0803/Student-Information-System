from django.db import models
from django.utils import timezone
from django.core.validators import RegexValidator
from accounts.models import User


class Department(models.Model):
    """Academic departments"""
    
    department_name = models.CharField(max_length=100, unique=True)
    department_code = models.CharField(max_length=10, unique=True)
    head_of_department = models.CharField(max_length=100, blank=True)
    established_date = models.DateField(blank=True, null=True)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        db_table = 'departments'
        verbose_name = 'Department'
        verbose_name_plural = 'Departments'
        ordering = ['department_name']
    
    def __str__(self):
        return f"{self.department_code} - {self.department_name}"


class Program(models.Model):
    """Academic programs/degrees"""
    
    DEGREE_TYPES = [
        ('bachelor', 'Bachelor\'s Degree'),
        ('master', 'Master\'s Degree'),
        ('phd', 'PhD'),
        ('diploma', 'Diploma'),
    ]
    
    program_name = models.CharField(max_length=100)
    program_code = models.CharField(max_length=10, unique=True)
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='programs')
    duration_years = models.PositiveIntegerField()
    degree_type = models.CharField(max_length=20, choices=DEGREE_TYPES)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        db_table = 'programs'
        verbose_name = 'Program'
        verbose_name_plural = 'Programs'
        ordering = ['program_name']
    
    def __str__(self):
        return f"{self.program_code} - {self.program_name}"


class AcademicYear(models.Model):
    """Academic year management"""
    
    year_name = models.CharField(max_length=20, unique=True)  # e.g., "2024-25"
    start_date = models.DateField()
    end_date = models.DateField()
    is_current = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        db_table = 'academic_years'
        verbose_name = 'Academic Year'
        verbose_name_plural = 'Academic Years'
        ordering = ['-start_date']
    
    def __str__(self):
        return self.year_name
    
    def save(self, *args, **kwargs):
        # Ensure only one current academic year
        if self.is_current:
            AcademicYear.objects.filter(is_current=True).update(is_current=False)
        super().save(*args, **kwargs)


class Semester(models.Model):
    """Academic semester information"""
    
    SEMESTER_CHOICES = [
        ('fall', 'Fall Semester'),
        ('spring', 'Spring Semester'),
        ('summer', 'Summer Semester'),
    ]
    
    semester_name = models.CharField(max_length=20, choices=SEMESTER_CHOICES)
    academic_year = models.ForeignKey(AcademicYear, on_delete=models.CASCADE, related_name='semesters')
    start_date = models.DateField()
    end_date = models.DateField()
    is_current = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        db_table = 'semesters'
        verbose_name = 'Semester'
        verbose_name_plural = 'Semesters'
        unique_together = ['semester_name', 'academic_year']
        ordering = ['-academic_year', 'semester_name']
    
    def __str__(self):
        return f"{self.get_semester_name_display()} {self.academic_year.year_name}"


class Student(models.Model):
    """Student profile and academic information"""
    
    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
        ('O', 'Other'),
    ]
    
    YEAR_CHOICES = [
        (1, 'First Year'),
        (2, 'Second Year'),
        (3, 'Third Year'),
        (4, 'Fourth Year'),
        (5, 'Fifth Year'),
    ]
    
    # Link to User model
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='student_profile')
    
    # Student identification
    roll_number = models.CharField(
        max_length=15, 
        unique=True,
        validators=[RegexValidator(r'^[A-Z0-9]+$', 'Roll number must contain only uppercase letters and numbers')]
    )
    
    # Personal information
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    date_of_birth = models.DateField()
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)
    phone = models.CharField(max_length=15, blank=True)
    address = models.TextField(blank=True)
    photo = models.ImageField(upload_to='student_photos/', blank=True, null=True)
    
    # Academic information
    program = models.ForeignKey(Program, on_delete=models.CASCADE, related_name='students')
    year_of_study = models.PositiveIntegerField(choices=YEAR_CHOICES)
    admission_date = models.DateField()
    is_active = models.BooleanField(default=True)
    
    # Timestamps
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'students'
        verbose_name = 'Student'
        verbose_name_plural = 'Students'
        ordering = ['roll_number']
    
    def __str__(self):
        return f"{self.roll_number} - {self.get_full_name()}"
    
    def get_full_name(self):
        return f"{self.first_name} {self.last_name}"
    
    @property
    def current_semester(self):
        """Get current semester for the student"""
        return Semester.objects.filter(is_current=True).first()
    
    def save(self, *args, **kwargs):
        # Auto-generate roll number if not provided
        if not self.roll_number:
            year = timezone.now().year
            program_code = self.program.program_code
            # Get the last student number for this program and year
            last_student = Student.objects.filter(
                roll_number__startswith=f"{program_code}{year}"
            ).order_by('roll_number').last()
            
            if last_student:
                last_num = int(last_student.roll_number[-3:])
                new_num = last_num + 1
            else:
                new_num = 1
            
            self.roll_number = f"{program_code}{year}{new_num:03d}"
        
        super().save(*args, **kwargs)


class Faculty(models.Model):
    """Faculty member information"""
    
    DESIGNATION_CHOICES = [
        ('professor', 'Professor'),
        ('associate_professor', 'Associate Professor'),
        ('assistant_professor', 'Assistant Professor'),
        ('lecturer', 'Lecturer'),
        ('visiting_faculty', 'Visiting Faculty'),
    ]
    
    # Link to User model
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='faculty_profile')
    
    # Faculty identification
    employee_id = models.CharField(max_length=20, unique=True)
    
    # Personal information
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    phone = models.CharField(max_length=15, blank=True)
    email = models.EmailField()
    
    # Professional information
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='faculty')
    designation = models.CharField(max_length=30, choices=DESIGNATION_CHOICES)
    hire_date = models.DateField()
    is_active = models.BooleanField(default=True)
    
    # Timestamps
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'faculty'
        verbose_name = 'Faculty'
        verbose_name_plural = 'Faculty'
        ordering = ['employee_id']
    
    def __str__(self):
        return f"{self.employee_id} - {self.get_full_name()}"
    
    def get_full_name(self):
        return f"{self.first_name} {self.last_name}"
