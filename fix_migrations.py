import os
import django
from django.core.management import execute_from_command_line

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'school.settings')
django.setup()

print("Создание миграций...")
execute_from_command_line(['manage.py', 'makemigrations', 'accounts'])

print("Применение миграций...")
execute_from_command_line(['manage.py', 'migrate'])

print("Создание администратора...")
from django.contrib.auth import get_user_model
User = get_user_model()

if not User.objects.filter(username='admin').exists():
    user = User.objects.create_superuser(
        username='admin',
        email='admin@school.ru',
        password='admin123',
        first_name='Администратор',
        last_name='Системы',
        role='admin'
    )
    print("✓ Администратор создан: admin / admin123")
else:
    print("✓ Администратор уже существует")

print("✓ База данных готова!")