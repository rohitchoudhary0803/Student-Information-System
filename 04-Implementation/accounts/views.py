from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Notification, AuditLog


@login_required
def dashboard(request):
    """Main dashboard view for different user roles"""
    user = request.user
    context = {
        'user': user,
        'recent_notifications': Notification.objects.filter(user=user, is_read=False)[:5],
    }
    
    # Role-specific dashboard data
    if user.is_student:
        from students.models import Student
        from courses.models import Enrollment
        from attendance.models import AttendanceSummary
        from grades.models import GPA
        
        try:
            student = user.student_profile
            context.update({
                'student': student,
                'enrollments': Enrollment.objects.filter(student=student, status='enrolled'),
                'attendance_summaries': AttendanceSummary.objects.filter(student=student),
                'current_gpa': GPA.objects.filter(student=student).order_by('-calculated_at').first(),
            })
        except Student.DoesNotExist:
            messages.warning(request, 'Student profile not found. Please contact administrator.')
    
    elif user.is_faculty:
        from students.models import Faculty
        from courses.models import CourseFaculty
        
        try:
            faculty = user.faculty_profile
            context.update({
                'faculty': faculty,
                'assigned_courses': CourseFaculty.objects.filter(faculty=faculty, is_active=True),
            })
        except Faculty.DoesNotExist:
            messages.warning(request, 'Faculty profile not found. Please contact administrator.')
    
    elif user.is_admin_staff or user.is_system_admin:
        from students.models import Student, Faculty
        from courses.models import Course
        
        context.update({
            'total_students': Student.objects.filter(is_active=True).count(),
            'total_faculty': Faculty.objects.filter(is_active=True).count(),
            'total_courses': Course.objects.filter(is_active=True).count(),
            'recent_audit_logs': AuditLog.objects.all()[:10],
        })
    
    return render(request, 'accounts/dashboard.html', context)


@login_required
def profile(request):
    """User profile view"""
    context = {
        'user': request.user,
    }
    
    # Add role-specific profile data
    if hasattr(request.user, 'student_profile'):
        context['student'] = request.user.student_profile
    elif hasattr(request.user, 'faculty_profile'):
        context['faculty'] = request.user.faculty_profile
    
    return render(request, 'accounts/profile.html', context)


@login_required
def notifications(request):
    """User notifications view"""
    user_notifications = Notification.objects.filter(user=request.user).order_by('-created_at')
    
    # Mark notifications as read when viewed
    unread_notifications = user_notifications.filter(is_read=False)
    unread_notifications.update(is_read=True)
    
    context = {
        'notifications': user_notifications,
    }
    
    return render(request, 'accounts/notifications.html', context)
