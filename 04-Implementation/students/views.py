from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from .models import Student, Faculty


@login_required
def student_list(request):
    """List all students"""
    students = Student.objects.filter(is_active=True).select_related('program', 'user')
    context = {'students': students}
    return render(request, 'students/student_list.html', context)


@login_required
def student_detail(request, student_id):
    """Student detail view"""
    student = get_object_or_404(Student, id=student_id, is_active=True)
    context = {'student': student}
    return render(request, 'students/student_detail.html', context)


@login_required
def student_profile(request):
    """Current student's profile view"""
    if not request.user.is_student:
        return JsonResponse({'error': 'Access denied'}, status=403)
    
    try:
        student = request.user.student_profile
        context = {'student': student}
        return render(request, 'students/student_profile.html', context)
    except Student.DoesNotExist:
        return JsonResponse({'error': 'Student profile not found'}, status=404)


@login_required
def faculty_list(request):
    """List all faculty members"""
    faculty = Faculty.objects.filter(is_active=True).select_related('department', 'user')
    context = {'faculty': faculty}
    return render(request, 'students/faculty_list.html', context)


@login_required
def faculty_detail(request, faculty_id):
    """Faculty detail view"""
    faculty = get_object_or_404(Faculty, id=faculty_id, is_active=True)
    context = {'faculty': faculty}
    return render(request, 'students/faculty_detail.html', context)
