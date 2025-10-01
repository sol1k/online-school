import os
import sys
import django

print("=== ЗАПУСК ДИАГНОСТИКИ ===")

# Добавляем текущую папку в путь
sys.path.append('.')

try:
    # 1. Проверяем настройки
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'school.settings')
    print("✓ Настройки загружены")
    
    # 2. Проверяем Django
    django.setup()
    print("✓ Django настроен")
    
    # 3. Проверяем модели
    from accounts.models import User
    print("✓ Модели загружены")
    
    # 4. Запускаем сервер
    print("✓ Запуск сервера...")
    from django.core.management import execute_from_command_line
    execute_from_command_line(['manage.py', 'runserver', '0.0.0.0:8000'])
    
except Exception as e:
    print(f"✗ ОШИБКА: {e}")
    print("Детали ошибки:")
    import traceback
    traceback.print_exc()
    input("Нажмите Enter для выхода...")