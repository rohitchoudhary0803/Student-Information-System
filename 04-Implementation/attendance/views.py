from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from .models import Attendance, AttendanceSummary


@login_required
def attendance_list(request):
    """List attendance records"""
    context = {}
    return render(request, 'attendance/attendance_list.html', context)


@login_required
def mark_attendance(request):
    """Mark attendance for courses"""
    if not request.user.is_faculty:
        return JsonResponse({'error': 'Access denied'}, status=403)
    
    context = {}
    return render(request, 'attendance/mark_attendance.html', context)


@login_required
def attendance_summary(request):
    """View attendance summary"""
    context = {}
    return render(request, 'attendance/attendance_summary.html', context)


@login_required
def attendance_report(request):
    """Generate attendance reports"""
    context = {}
    return render(request, 'attendance/attendance_report.html', context)
