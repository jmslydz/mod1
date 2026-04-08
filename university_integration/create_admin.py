import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'university_integration.settings')
django.setup()

from django.contrib.auth.models import User

if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@university.edu', 'admin123')
    print('Admin created: admin / admin123')
else:
    print('Admin already exists: admin / admin123')
