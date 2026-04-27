from django.shortcuts import render
from django.http import JsonResponse
from django.db.models import Max, Min, Avg, Count
from .models import Course, CourseMember, CourseContent
from django.contrib.auth.models import User

# 1. Mengambil semua kursus (allCourse)
def allCourse(request):
    all_courses = Course.objects.all()
    result = []
    for course in all_courses:
        record = {
            'id': course.id,
            'name': course.name,
            'description': course.description,
            'price': course.price,
            'teacher': {
                'id': course.teacher.id,
                'username': course.teacher.username,
                'email': course.teacher.email,
                'fullname': f"{course.teacher.first_name} {course.teacher.last_name}"
            }
        }
        result.append(record)
    return JsonResponse(result, safe=False)

# 2. Statistik Harga Kursus (courseStat) - Sesuai halaman 15 di PDF
def courseStat(request):
    courses = Course.objects.all()
    stats = courses.aggregate(
        max_price=Max('price'),
        min_price=Min('price'),
        avg_price=Avg('price')
    )
    result = {
        'course_count': len(courses),
        'courses': stats
    }
    return JsonResponse(result, safe=False)

# 3. Statistik Member per Kursus (courseMemberStat) - Sesuai halaman 16 di PDF
def courseMemberStat(request):
    # Menggunakan annotate untuk menghitung jumlah member di tiap kursus
    courses = Course.objects.all().annotate(member_num=Count('coursemember'))
    
    course_data = []
    for course in courses:
        record = {
            'id': course.id,
            'name': course.name,
            'price': course.price,
            'member_count': course.member_num
        }
        course_data.append(record)
        
    result = {
        'data_count': len(course_data), 
        'data': course_data
    }
    return JsonResponse(result)