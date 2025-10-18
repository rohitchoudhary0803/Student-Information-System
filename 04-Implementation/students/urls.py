from django.urls import path
from . import views

app_name = 'students'

urlpatterns = [
    # Student management URLs
    path('', views.student_list, name='student_list'),
    path('<int:student_id>/', views.student_detail, name='student_detail'),
    path('profile/', views.student_profile, name='student_profile'),
    
    # Faculty management URLs
    path('faculty/', views.faculty_list, name='faculty_list'),
    path('faculty/<int:faculty_id>/', views.faculty_detail, name='faculty_detail'),
]
