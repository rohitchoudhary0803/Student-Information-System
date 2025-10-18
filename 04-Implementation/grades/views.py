from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from .models import Grade, GPA


@login_required
def grade_list(request):
    """List grades"""
    context = {}
    return render(request, 'grades/grade_list.html', context)


@login_required
def enter_grades(request):
    """Enter grades for assessments"""
    if not request.user.is_faculty:
        return JsonResponse({'error': 'Access denied'}, status=403)
    
    context = {}
    return render(request, 'grades/enter_grades.html', context)


@login_required
def gpa_report(request):
    """View GPA reports"""
    context = {}
    return render(request, 'grades/gpa_report.html', context)


@login_required
def transcript(request):
    """Generate student transcript"""
    context = {}
    return render(request, 'grades/transcript.html', context)
