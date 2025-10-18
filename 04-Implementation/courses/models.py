from django.db import models
from django.utils import timezone
from django.core.validators import MinValueValidator, MaxValueValidator
from students.models import Student, Faculty, Semester


class Course(models.Model):
    """Course information and metadata"""
    
    course_code = models.CharField(max_length=20, unique=True)
    course_name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    credits = models.DecimalField(
        max_digits=3, 
        decimal_places=1, 
        validators=[MinValueValidator(0.5), MaxValueValidator(10.0)]
    )
    semester = models.ForeignKey(Semester, on_delete=models.CASCADE, related_name='courses')
    max_capacity = models.PositiveIntegerField(default=50)
    is_active = models.BooleanField(default=True)
    
    # Prerequisites
    prerequisites = models.ManyToManyField('self', blank=True, symmetrical=False)
    
    # Timestamps
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'courses'
        verbose_name = 'Course'
        verbose_name_plural = 'Courses'
        ordering = ['course_code']
    
    def __str__(self):
        return f"{self.course_code} - {self.course_name}"
    
    @property
    def enrolled_count(self):
        """Get number of enrolled students"""
        return self.enrollments.filter(status='enrolled').count()
    
    @property
    def available_slots(self):
        """Get available enrollment slots"""
        return self.max_capacity - self.enrolled_count
    
    def can_enroll(self):
        """Check if course has available slots"""
        return self.available_slots > 0


class CourseFaculty(models.Model):
    """Faculty-Course assignment relationship"""
    
    ROLE_CHOICES = [
        ('instructor', 'Instructor'),
        ('assistant', 'Teaching Assistant'),
        ('coordinator', 'Course Coordinator'),
    ]
    
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='faculty_assignments')
    faculty = models.ForeignKey(Faculty, on_delete=models.CASCADE, related_name='course_assignments')
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='instructor')
    assigned_date = models.DateField(default=timezone.now)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        db_table = 'course_faculty'
        verbose_name = 'Course Faculty Assignment'
        verbose_name_plural = 'Course Faculty Assignments'
        unique_together = ['course', 'faculty', 'role']
        ordering = ['course', 'role']
    
    def __str__(self):
        return f"{self.course.course_code} - {self.faculty.get_full_name()} ({self.get_role_display()})"


class Enrollment(models.Model):
    """Student-Course enrollment relationship"""
    
    STATUS_CHOICES = [
        ('enrolled', 'Enrolled'),
        ('dropped', 'Dropped'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
    ]
    
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='enrollments')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='enrollments')
    enrollment_date = models.DateField(default=timezone.now)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='enrolled')
    final_grade = models.CharField(max_length=5, blank=True, null=True)  # A+, A, B+, etc.
    grade_points = models.DecimalField(
        max_digits=3, 
        decimal_places=2, 
        blank=True, 
        null=True,
        validators=[MinValueValidator(0.0), MaxValueValidator(10.0)]
    )
    credits_earned = models.DecimalField(
        max_digits=3, 
        decimal_places=1, 
        blank=True, 
        null=True
    )
    
    # Timestamps
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'enrollments'
        verbose_name = 'Enrollment'
        verbose_name_plural = 'Enrollments'
        unique_together = ['student', 'course']
        ordering = ['-enrollment_date']
    
    def __str__(self):
        return f"{self.student.roll_number} - {self.course.course_code} ({self.get_status_display()})"
    
    def calculate_credits_earned(self):
        """Calculate credits earned based on grade"""
        if self.status == 'completed' and self.grade_points and self.grade_points >= 4.0:
            self.credits_earned = self.course.credits
        else:
            self.credits_earned = 0
        return self.credits_earned
    
    def save(self, *args, **kwargs):
        # Auto-calculate credits earned
        self.calculate_credits_earned()
        super().save(*args, **kwargs)


class Assessment(models.Model):
    """Course assessments and evaluations"""
    
    ASSESSMENT_TYPES = [
        ('assignment', 'Assignment'),
        ('quiz', 'Quiz'),
        ('midterm', 'Midterm Exam'),
        ('final', 'Final Exam'),
        ('project', 'Project'),
        ('presentation', 'Presentation'),
        ('lab', 'Lab Work'),
    ]
    
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='assessments')
    assessment_name = models.CharField(max_length=100)
    assessment_type = models.CharField(max_length=20, choices=ASSESSMENT_TYPES)
    max_marks = models.DecimalField(
        max_digits=6, 
        decimal_places=2,
        validators=[MinValueValidator(0.0)]
    )
    weightage = models.DecimalField(
        max_digits=5, 
        decimal_places=2,
        validators=[MinValueValidator(0.0), MaxValueValidator(100.0)],
        help_text="Percentage weightage in final grade"
    )
    due_date = models.DateTimeField(blank=True, null=True)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    
    # Timestamps
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'assessments'
        verbose_name = 'Assessment'
        verbose_name_plural = 'Assessments'
        ordering = ['course', 'due_date']
    
    def __str__(self):
        return f"{self.course.course_code} - {self.assessment_name}"
    
    @property
    def is_overdue(self):
        """Check if assessment is overdue"""
        if self.due_date:
            return timezone.now() > self.due_date
        return False
