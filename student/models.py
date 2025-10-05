from django.db import models

# Create your models here.

class Department(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name
    
class Course(models.Model):
    code = models.CharField(max_length=20, primary_key=True)
    title = models.CharField(max_length=50)
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name="courses")

    def __str__(self):
      return f"{self.title} - {self.code}"

class Student(models.Model):
    name = models.CharField(max_length=50)
    email = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    photo = models.ImageField(upload_to='media/', null=True, blank=True)
    courses = models.ManyToManyField(Course, related_name="students", null=True, blank=True)
    department = models.OneToOneField(Department, on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        return self.name
    

    

