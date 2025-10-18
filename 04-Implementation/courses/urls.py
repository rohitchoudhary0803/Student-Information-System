from django.urls import path
from . import views

app_name = 'courses'

urlpatterns = [
    # Course management URLs
    path('', views.course_list, name='course_list'),
    path('<int:course_id>/', views.course_detail, name='course_detail'),
    path('enroll/', views.course_enrollment, name='course_enrollment'),
    path('<int:course_id>/enroll/', views.enroll_student, name='enroll_student'),
]
