
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView,UpdateView, DeleteView
from .forms import StudentForm
from .models import Student
from django.contrib.auth.views import LoginView, LogoutView
# Create your views here.

    
    
class StudentListView(LoginRequiredMixin, ListView):
    login_url = 'login'
    model = Student
    template_name = 'students/student_list.html'
    context_object_name = 'students'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_students'] = Student.objects.count()
        context['active_courses'] = Student.objects.count()  # Placeholder for active courses count
        context['pending_fees'] = Student.objects.count()
        return context 
    
    
    
class StudentCreateView(LoginRequiredMixin, CreateView):
    login_url = 'login'
    model = Student
    form_class = StudentForm
    template_name = 'students/student_form.html'  # Same template as update
    success_url = reverse_lazy('student-list')  # Redirect after saving
    
    def form_valid(self, form):
        messages.success(self.request, 'Student added successfully!')
        return super().form_valid(form)
    
    def form_invalid(self,form):
        messages.error(self.request, 'Error adding student. Please check the form.')
        return super().form_invalid(form)
    
    
    
class StudentDashboardView(LoginRequiredMixin, ListView):
    login_url = 'login'
    model = Student
    template_name = 'students/dashboard.html'
    context_object_name = 'students'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_students'] = Student.objects.count()
        context['active_courses'] = Student.objects.count()  # Placeholder for active courses count
        context['pending_fees'] = Student.objects.count()
        return context
    
    
class StudentUpdateView(LoginRequiredMixin, UpdateView):
    login_url = 'login'
    model= Student
    form_class = StudentForm
    template_name = 'students/student_form.html'  # Reuse the same template
    success_url = reverse_lazy('student-list')  # Redirect after saving
    
    def form_valid(self, form):
        messages.success(self.request, 'Student updated successfully!')
        return super().form_valid(form)
    
    def form_invalid(self,form):
        messages.error(self.request, 'Error updating student. Please check the form.')
        return super().form_invalid(form)
    
    
    
class StudentDeleteView(LoginRequiredMixin, DeleteView):
    login_url = 'login'
    model = Student
    template_name = 'students/student_confirm_delete.html'
    success_url = reverse_lazy('student-list')
    
    
    
    
    
class ReportView(LoginRequiredMixin, ListView):
    login_url = 'login'
    model = Student
    template_name = 'students/report.html'
    context_object_name = 'students'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_students'] = Student.objects.count()
        context['active_courses'] = Student.objects.count()  # Placeholder for active courses count
        context['pending_fees'] = Student.objects.count()
        return context
    
     
class SettingsView(LoginRequiredMixin, ListView):
    login_url = 'login'
    model = Student
    template_name = 'students/settings.html'
    context_object_name = 'students'
    redirect_url = 'Student-list'
    
    
    
class LoginView(LoginView):
    template_name = 'students/login.html'
   
       
class LogoutView(LogoutView):
    next_page = 'login'