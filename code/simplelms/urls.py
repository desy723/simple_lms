from django.contrib import admin
from django.urls import path
from core.views import allCourse, courseStat, courseMemberStat

urlpatterns = [
    path('admin/', admin.site.urls),
    # Kita ganti rute todo_list yang error tadi dengan ini:
    path('api/courses/', allCourse, name='all_course'),
    path('api/stats/', courseStat, name='course_stat'),
    path('api/member-stats/', courseMemberStat, name='member_stat'),
]