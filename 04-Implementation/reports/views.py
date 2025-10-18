from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse


@login_required
def report_dashboard(request):
    """Report dashboard"""
    context = {}
    return render(request, 'reports/report_dashboard.html', context)


@login_required
def student_reports(request):
    """Generate student reports"""
    context = {}
    return render(request, 'reports/student_reports.html', context)


@login_required
def attendance_reports(request):
    """Generate attendance reports"""
    context = {}
    return render(request, 'reports/attendance_reports.html', context)


@login_required
def academic_reports(request):
    """Generate academic reports"""
    context = {}
    return render(request, 'reports/academic_reports.html', context)
