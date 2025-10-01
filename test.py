import os
import django
from django.conf import settings

# Проверяем базовые настройки
try:
    # Настройка Django
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'school.settings')
    django.setup()
    
    print("✓ Django настроен корректно")
    print(f"✓ DEBUG режим: {settings.DEBUG}")
    print(f"✓ База данных: {settings.DATABASES['default']['ENGINE']}")
    
    # Проверяем модели
    from accounts.models import User
    print("✓ Модели загружены")
    
    # Пробуем создать суперпользователя через код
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
        print("✓ Создан администратор: admin / admin123")
    else:
        print("✓ Администратор уже существует")
        
except Exception as e:
    print(f"✗ Ошибка: {e}")
    print("Подробности ошибки:")
    import traceback
    traceback.print_exc()