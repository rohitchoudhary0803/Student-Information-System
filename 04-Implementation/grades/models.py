from django.db import models
from django.utils import timezone
from django.core.validators import MinValueValidator, MaxValueValidator
from students.models import Student, Faculty
from courses.models import Assessment, Enrollment


class Grade(models.Model):
    """Assessment grades and marks"""
    
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='grades')
    assessment = models.ForeignKey(Assessment, on_delete=models.CASCADE, related_name='grades')
    marks_obtained = models.DecimalField(
        max_digits=6, 
        decimal_places=2,
        validators=[MinValueValidator(0.0)]
    )
    grade_letter = models.CharField(max_length=5, blank=True)  # A+, A, B+, etc.
    grade_points = models.DecimalField(
        max_digits=3, 
        decimal_places=2,
        validators=[MinValueValidator(0.0), MaxValueValidator(10.0)],
        blank=True,
        null=True
    )
    entered_by = models.ForeignKey(Faculty, on_delete=models.SET_NULL, null=True, related_name='entered_grades')
    entered_at = models.DateTimeField(default=timezone.now)
    modified_at = models.DateTimeField(auto_now=True)
    comments = models.TextField(blank=True)
    
    class Meta:
        db_table = 'grades'
        verbose_name = 'Grade'
        verbose_name_plural = 'Grades'
        unique_together = ['student', 'assessment']
        ordering = ['-entered_at']
    
    def __str__(self):
        return f"{self.student.roll_number} - {self.assessment.assessment_name} - {self.marks_obtained}/{self.assessment.max_marks}"
    
    def calculate_grade_points(self):
        """Calculate grade points based on percentage"""
        if self.assessment.max_marks > 0:
            percentage = (self.marks_obtained / self.assessment.max_marks) * 100
            
            # Grade point calculation based on 10-point scale
            if percentage >= 90:
                self.grade_letter = 'A+'
                self.grade_points = 10.0
            elif percentage >= 80:
                self.grade_letter = 'A'
                self.grade_points = 9.0
            elif percentage >= 70:
                self.grade_letter = 'B+'
                self.grade_points = 8.0
            elif percentage >= 60:
                self.grade_letter = 'B'
                self.grade_points = 7.0
            elif percentage >= 50:
                self.grade_letter = 'C+'
                self.grade_points = 6.0
            elif percentage >= 40:
                self.grade_letter = 'C'
                self.grade_points = 5.0
            elif percentage >= 35:
                self.grade_letter = 'D'
                self.grade_points = 4.0
            else:
                self.grade_letter = 'F'
                self.grade_points = 0.0
        
        return self.grade_points
    
    def save(self, *args, **kwargs):
        # Auto-calculate grade points
        self.calculate_grade_points()
        super().save(*args, **kwargs)
        
        # Update course grade for the student
        self.update_course_grade()
    
    def update_course_grade(self):
        """Update overall course grade for the student"""
        try:
            enrollment = Enrollment.objects.get(
                student=self.student,
                course=self.assessment.course
            )
            
            # Calculate weighted average of all assessments
            course_grades = Grade.objects.filter(
                student=self.student,
                assessment__course=self.assessment.course
            )
            
            total_weighted_points = 0
            total_weightage = 0
            
            for grade in course_grades:
                if grade.grade_points is not None:
                    weighted_points = grade.grade_points * (grade.assessment.weightage / 100)
                    total_weighted_points += weighted_points
                    total_weightage += grade.assessment.weightage
            
            if total_weightage > 0:
                # Calculate final grade points
                final_grade_points = (total_weighted_points / total_weightage) * 100
                
                # Convert to letter grade
                if final_grade_points >= 90:
                    final_grade = 'A+'
                    grade_points = 10.0
                elif final_grade_points >= 80:
                    final_grade = 'A'
                    grade_points = 9.0
                elif final_grade_points >= 70:
                    final_grade = 'B+'
                    grade_points = 8.0
                elif final_grade_points >= 60:
                    final_grade = 'B'
                    grade_points = 7.0
                elif final_grade_points >= 50:
                    final_grade = 'C+'
                    grade_points = 6.0
                elif final_grade_points >= 40:
                    final_grade = 'C'
                    grade_points = 5.0
                elif final_grade_points >= 35:
                    final_grade = 'D'
                    grade_points = 4.0
                else:
                    final_grade = 'F'
                    grade_points = 0.0
                
                # Update enrollment record
                enrollment.final_grade = final_grade
                enrollment.grade_points = grade_points
                
                # Update status based on grade
                if grade_points >= 4.0:
                    enrollment.status = 'completed'
                else:
                    enrollment.status = 'failed'
                
                enrollment.save()
        
        except Enrollment.DoesNotExist:
            pass


class GPA(models.Model):
    """Student GPA calculation and tracking"""
    
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='gpa_records')
    semester = models.ForeignKey('students.Semester', on_delete=models.CASCADE, related_name='gpa_records')
    semester_gpa = models.DecimalField(
        max_digits=4, 
        decimal_places=2,
        validators=[MinValueValidator(0.0), MaxValueValidator(10.0)],
        default=0.0
    )
    cumulative_gpa = models.DecimalField(
        max_digits=4, 
        decimal_places=2,
        validators=[MinValueValidator(0.0), MaxValueValidator(10.0)],
        default=0.0
    )
    total_credits_attempted = models.DecimalField(
        max_digits=6, 
        decimal_places=1, 
        default=0.0
    )
    total_credits_earned = models.DecimalField(
        max_digits=6, 
        decimal_places=1, 
        default=0.0
    )
    calculated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'gpa'
        verbose_name = 'GPA'
        verbose_name_plural = 'GPA Records'
        unique_together = ['student', 'semester']
        ordering = ['-semester__start_date']
    
    def __str__(self):
        return f"{self.student.roll_number} - {self.semester} - CGPA: {self.cumulative_gpa}"
    
    def calculate_gpa(self):
        """Calculate semester and cumulative GPA"""
        # Calculate semester GPA
        semester_enrollments = Enrollment.objects.filter(
            student=self.student,
            course__semester=self.semester,
            status__in=['completed', 'failed']
        )
        
        semester_grade_points = 0
        semester_credits = 0
        
        for enrollment in semester_enrollments:
            if enrollment.grade_points is not None:
                semester_grade_points += enrollment.grade_points * float(enrollment.course.credits)
                semester_credits += float(enrollment.course.credits)
        
        if semester_credits > 0:
            self.semester_gpa = semester_grade_points / semester_credits
        else:
            self.semester_gpa = 0.0
        
        # Calculate cumulative GPA
        all_enrollments = Enrollment.objects.filter(
            student=self.student,
            status__in=['completed', 'failed']
        )
        
        total_grade_points = 0
        total_credits = 0
        credits_earned = 0
        
        for enrollment in all_enrollments:
            if enrollment.grade_points is not None:
                total_grade_points += enrollment.grade_points * float(enrollment.course.credits)
                total_credits += float(enrollment.course.credits)
                
                if enrollment.credits_earned:
                    credits_earned += float(enrollment.credits_earned)
        
        if total_credits > 0:
            self.cumulative_gpa = total_grade_points / total_credits
        else:
            self.cumulative_gpa = 0.0
        
        self.total_credits_attempted = total_credits
        self.total_credits_earned = credits_earned
        
        self.save()
        return self.cumulative_gpa
