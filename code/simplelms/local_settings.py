from django.conf import settings

DEBUG = True
ALLOWED_HOSTS = ['*']

# Menambahkan aplikasi 'core' ke daftar aplikasi Django
# Gunakan list langsung agar tidak error "not defined"
INSTALLED_APPS_LOCAL = [
    'core',
]

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql_psycopg2',
        'NAME': 'todo_db',            # Nama DB tugas Anda
        'USER': 'simple_user',        # Sesuai docker-compose
        'PASSWORD': 'simple_password', # Sesuai docker-compose
        'HOST': 'simple_db',          # Nama container database
        'PORT': '5432',
    }
}