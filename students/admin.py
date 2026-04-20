from django.contrib import admin

from .models import Attendance, Behavior, Certification, Internship, Marks, Semester, Student, Subject

admin.site.register(Semester)
admin.site.register(Student)
admin.site.register(Subject)
admin.site.register(Marks)
admin.site.register(Attendance)
admin.site.register(Behavior)
admin.site.register(Internship)
admin.site.register(Certification)

# Register your models here.
