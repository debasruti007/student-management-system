from django.urls import path
from . import views

urlpatterns = [
    # Home / Dashboard
    path('', views.index, name='home'),

    # Students
    path('student_list/', views.student_list, name='student_list'),
    path('student/add/', views.add_student, name='add_student'),
    path('student/<int:student_id>/', views.student_detail, name='student_detail'),
    path('student/update/<int:student_id>/', views.update_student, name='update_student'),
    path('student/delete/<int:student_id>/', views.delete_student, name='delete_student'),

    # Achievements
    path('achievement/add/<int:student_id>/', views.add_achievement, name='add_achievement'),
    path('achievement/update/<int:achievement_id>/', views.update_achievement, name='update_achievement'),
    path('achievement/delete/<int:achievement_id>/', views.delete_achievement, name='delete_achievement'),
    
]
