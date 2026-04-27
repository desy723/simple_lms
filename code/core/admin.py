from django.contrib import admin
from .models import Completion, Course, CourseMember, CourseContent, Comment

# Mendaftarkan model ke Django Admin
admin.site.register(Course)
admin.site.register(CourseMember)
admin.site.register(CourseContent)
admin.site.register(Comment)
admin.site.register(Completion)
