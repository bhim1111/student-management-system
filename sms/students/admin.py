from django.contrib import admin

# Register your models here.
from .models import Student

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'class_name', 'email', 'created_at')
    search_fields = ('name', 'email')
    list_filter = ('class_name', 'created_at')
    ordering = ('-created_at',)




    

