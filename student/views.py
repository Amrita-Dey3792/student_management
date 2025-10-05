from django.shortcuts import render
from django.http import HttpResponse
from .models import Student
from django.db.models import Count
from django.db import connection

# Create your views here.

def student_list(request):
    students = Student.objects.annotate(
        total_course=Count('courses')
    ).values('id', 'name', 'email', 'phone', 'total_course')

    print('|--------------------------------------------------------------------------------------------------|')
    print(f"|{'ID'.ljust(20)}|{'Name'.ljust(20)}|{'Email'.ljust(20)}|{'phone'.ljust(20)}|Total Course")
    print('|--------------------------------------------------------------------------------------------------|')

    for student in students:
        print(f"|{str(student['id']).ljust(20)}|{student['name'].ljust(20)}|{student['email'].ljust(20)}|{student['phone'].ljust(20)}|{student['total_course']}")
        print('|--------------------------------------------------------------------------------------------------|')
    return HttpResponse(f"Hello World!")