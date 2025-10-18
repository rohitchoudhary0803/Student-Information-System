from django.urls import path
from . import views

app_name = 'grades'

urlpatterns = [
    # Grade management URLs
    path('', views.grade_list, name='grade_list'),
    path('enter/', views.enter_grades, name='enter_grades'),
    path('gpa/', views.gpa_report, name='gpa_report'),
    path('transcript/', views.transcript, name='transcript'),
]
