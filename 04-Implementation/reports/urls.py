from django.urls import path
from . import views

app_name = 'reports'

urlpatterns = [
    # Report generation URLs
    path('', views.report_dashboard, name='report_dashboard'),
    path('student/', views.student_reports, name='student_reports'),
    path('attendance/', views.attendance_reports, name='attendance_reports'),
    path('academic/', views.academic_reports, name='academic_reports'),
]
