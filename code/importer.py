import os
import csv
import django

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'simplelms.settings')
django.setup()

from django.contrib.auth.models import User
from core.models import Course, CourseMember, CourseContent, Comment, Completion

def run_import():
    # 1. Import User
    print("Importing Users...")
    with open('./csv_data/user-data.csv', mode='r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            if not User.objects.filter(username=row['username']).exists():
                User.objects.create_user(
                    username=row['username'],
                    email=row['email'],
                    password=row['password'],
                    first_name=row.get('first_name', ''),
                    last_name=row.get('last_name', '')
                )
    
    # 2. Import Course
    print("Importing Courses...")
    with open('./csv_data/course-data.csv', mode='r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            teacher = User.objects.get(username=row['teacher_username'])
            Course.objects.get_or_create(
                name=row['name'],
                defaults={
                    'description': row['description'],
                    'price': int(row['price']),
                    'teacher': teacher
                }
            )

    # 3. Import Course Member
    print("Importing Members...")
    with open('./csv_data/member-data.csv', mode='r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            course = Course.objects.get(name=row['course_name'])
            user = User.objects.get(username=row['username'])
            CourseMember.objects.get_or_create(
                course=course,
                user=user,
                defaults={'role': row['role']}
            )

    # 4. Import Course Content
    print("Importing Contents...")
    with open('./csv_data/content-data.csv', mode='r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            course = Course.objects.get(name=row['course_name'])
            CourseContent.objects.get_or_create(
                name=row['name'],
                course=course,
                defaults={
                    'description': row['description'],
                    'video_url': row.get('video_url', '')
                }
            )

    # 5. Import Comment
    print("Importing Comments...")
    with open('./csv_data/comment-data.csv', mode='r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            user = User.objects.get(username=row['username'])
            content = CourseContent.objects.get(name=row['content_name'])
            Comment.objects.create(
                user=user,
                content=content,
                comment=row['comment']
            )

    # 6. Import Completion
    print("Importing Completions...")
    with open('./csv_data/completion-data.csv', mode='r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            user = User.objects.get(username=row['username'])
            course = Course.objects.get(name=row['course_name'])
            content = CourseContent.objects.get(name=row['content_name'])
            
            member = CourseMember.objects.get(user=user, course=course)
            Completion.objects.get_or_create(
                member=member,
                content=content
            )

    print("Import Berhasil!")

if __name__ == '__main__':
    run_import()