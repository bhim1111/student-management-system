# students/urls.py
from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView
from .views import  ReportView, SettingsView, StudentDeleteView, StudentListView, StudentCreateView, StudentUpdateView

urlpatterns = [
    path('student-list/', StudentListView.as_view(), name='student-list'),
    path('add-student/', StudentCreateView.as_view(), name='add-student'),
    path('dashboard/', StudentListView.as_view(), name='dashboard'),
    path('edit-student/<int:pk>/', StudentUpdateView.as_view(), name='edit-student'),
    path('delete-student/<int:pk>/', StudentDeleteView.as_view(), name='delete-student'),
    path('student-report/', ReportView.as_view(), name='student-report'),
    path('settings/', SettingsView.as_view(), name='settings'),
    path('logout/', LogoutView.as_view(next_page='login'), name='logout'),
    path('login/', LoginView.as_view(template_name='students/login.html'), name='login'),    
]
