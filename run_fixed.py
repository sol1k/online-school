import os
import sys
import django
from django.core.servers.basehttp import run

print("=== АЛЬТЕРНАТИВНЫЙ ЗАПУСК ===")

# Настройка Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'school.settings')

try:
    django.setup()
    print("✓ Django настроен")
    
    # Проверяем основные компоненты
    from django.core.handlers.wsgi import WSGIHandler
    application = WSGIHandler()
    print("✓ Приложение создано")
    
    # Запускаем сервер напрямую
    print("✓ Запуск сервера на 0.0.0.0:8000...")
    run('192.168.0.104', 8000, application)  # вместо 0.0.0.0
    
except Exception as e:
    print(f"✗ ОШИБКА: {e}")
    import traceback
    traceback.print_exc()
    input("Нажмите Enter для выхода...")