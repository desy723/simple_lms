from django.db import models
from django.contrib.auth.models import User

# 1. Tabel Mata Kuliah (Course)
class Course(models.Model):
    name = models.CharField("nama matkul", max_length=200)
    description = models.TextField("deskripsi", default="-")
    price = models.IntegerField("harga", default=10000)
    image = models.CharField("nama file gambar", max_length=200, null=True, blank=True) 
    teacher = models.ForeignKey(User, verbose_name="pengajar", on_delete=models.RESTRICT)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Mata Kuliah"
        verbose_name_plural = "Mata Kuliah"

    def __str__(self) -> str:
        return self.name

# 2. Tabel Member (Course Member)
ROLE_OPTIONS = [('std', "Siswa"), ('ast', "Asisten")]

class CourseMember(models.Model):
    course = models.ForeignKey(Course, verbose_name="matkul", on_delete=models.RESTRICT) 
    user = models.ForeignKey(User, verbose_name="siswa", on_delete=models.RESTRICT)
    role = models.CharField("peran", max_length=50, choices=ROLE_OPTIONS, default='std')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Subscriber Matkul"
        verbose_name_plural = "Subscriber Matkul"

# 3. Tabel Konten (Course Content)
class CourseContent(models.Model):
    name = models.CharField("judul konten", max_length=200)
    description = models.TextField("deskripsi", default="-")
    video_url = models.CharField("URL Video", max_length=200, null=True, blank=True)
    file_attachment = models.CharField("File Path", max_length=200, null=True, blank=True)
    course = models.ForeignKey(Course, verbose_name="matkul", on_delete=models.RESTRICT)
    parent = models.ForeignKey("self", verbose_name="induk", on_delete=models.RESTRICT, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Konten Matkul"
        verbose_name_plural = "Konten Matkul"

# 4. Tabel Komentar (Comment)
class Comment(models.Model):
    user = models.ForeignKey(User, verbose_name="pengguna", on_delete=models.CASCADE) 
    content = models.ForeignKey(CourseContent, verbose_name="konten", on_delete=models.CASCADE)
    comment = models.TextField('komentar')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Komentar"
        verbose_name_plural = "Komentar"

# 5. Tabel Penyelesaian (Completion)
class Completion(models.Model):
    member = models.ForeignKey(CourseMember, verbose_name="member", on_delete=models.CASCADE)
    content = models.ForeignKey(CourseContent, verbose_name="konten", on_delete=models.CASCADE)
    last_update = models.DateTimeField("terakhir update", auto_now=True)

    class Meta:
        verbose_name = "Penyelesaian Konten"
        verbose_name_plural = "Penyelesaian Konten"