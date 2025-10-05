
from django.contrib import admin
from .models import Course, Lesson, Enrollment, Progress, Certificate
admin.site.register([Course, Lesson, Enrollment, Progress, Certificate])
