from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from .models import Course, Enrollment


@login_required
def course_list(request):
    """List all courses"""
    courses = Course.objects.filter(is_active=True).select_related('semester')
    context = {'courses': courses}
    return render(request, 'courses/course_list.html', context)


@login_required
def course_detail(request, course_id):
    """Course detail view"""
    course = get_object_or_404(Course, id=course_id, is_active=True)
    context = {'course': course}
    return render(request, 'courses/course_detail.html', context)


@login_required
def course_enrollment(request):
    """Course enrollment view for students"""
    if not request.user.is_student:
        return JsonResponse({'error': 'Access denied'}, status=403)
    
    available_courses = Course.objects.filter(is_active=True)
    context = {'courses': available_courses}
    return render(request, 'courses/course_enrollment.html', context)


@login_required
def enroll_student(request, course_id):
    """Enroll student in a course"""
    if not request.user.is_student:
        return JsonResponse({'error': 'Access denied'}, status=403)
    
    course = get_object_or_404(Course, id=course_id, is_active=True)
    # Placeholder for enrollment logic
    context = {'course': course}
    return render(request, 'courses/enroll_confirm.html', context)
