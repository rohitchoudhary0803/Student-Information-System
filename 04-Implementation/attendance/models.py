from django.db import models
from django.utils import timezone
from django.core.validators import MinValueValidator, MaxValueValidator
from students.models import Student, Faculty
from courses.models import Course


class Attendance(models.Model):
    """Daily attendance records"""
    
    STATUS_CHOICES = [
        ('present', 'Present'),
        ('absent', 'Absent'),
        ('late', 'Late'),
        ('excused', 'Excused'),
    ]
    
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='attendance_records')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='attendance_records')
    date = models.DateField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='present')
    marked_by = models.ForeignKey(Faculty, on_delete=models.SET_NULL, null=True, related_name='marked_attendance')
    marked_at = models.DateTimeField(default=timezone.now)
    notes = models.TextField(blank=True)
    
    class Meta:
        db_table = 'attendance'
        verbose_name = 'Attendance'
        verbose_name_plural = 'Attendance Records'
        unique_together = ['student', 'course', 'date']
        ordering = ['-date', 'course', 'student']
    
    def __str__(self):
        return f"{self.student.roll_number} - {self.course.course_code} - {self.date} ({self.get_status_display()})"


class AttendanceSummary(models.Model):
    """Pre-calculated attendance summary for performance"""
    
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='attendance_summaries')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='attendance_summaries')
    total_classes = models.PositiveIntegerField(default=0)
    classes_attended = models.PositiveIntegerField(default=0)
    classes_missed = models.PositiveIntegerField(default=0)
    attendance_percentage = models.DecimalField(
        max_digits=5, 
        decimal_places=2, 
        default=0.00,
        validators=[MinValueValidator(0.0), MaxValueValidator(100.0)]
    )
    last_updated = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'attendance_summary'
        verbose_name = 'Attendance Summary'
        verbose_name_plural = 'Attendance Summaries'
        unique_together = ['student', 'course']
        ordering = ['student', 'course']
    
    def __str__(self):
        return f"{self.student.roll_number} - {self.course.course_code} - {self.attendance_percentage}%"
    
    def update_summary(self):
        """Update attendance summary from attendance records"""
        attendance_records = Attendance.objects.filter(
            student=self.student,
            course=self.course
        )
        
        self.total_classes = attendance_records.count()
        self.classes_attended = attendance_records.filter(
            status__in=['present', 'late']
        ).count()
        self.classes_missed = attendance_records.filter(
            status__in=['absent']
        ).count()
        
        if self.total_classes > 0:
            self.attendance_percentage = (self.classes_attended / self.total_classes) * 100
        else:
            self.attendance_percentage = 0.00
        
        self.save()
        return self.attendance_percentage
    
    @property
    def is_low_attendance(self):
        """Check if attendance is below 75%"""
        return self.attendance_percentage < 75.0
    
    @property
    def status_color(self):
        """Get color code for attendance status"""
        if self.attendance_percentage >= 90:
            return 'success'  # Green
        elif self.attendance_percentage >= 75:
            return 'warning'  # Yellow
        else:
            return 'danger'   # Red
