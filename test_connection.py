import requests
import threading
from django.core.management import execute_from_command_line
import os
import time

def start_server():
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'school.settings')
    execute_from_command_line(['manage.py', 'runserver', '8000'])

# Проверяем локальное подключение
try:
    response = requests.get('http://localhost:8000/', timeout=5)
    print(f"✓ Локальный сервер работает: {response.status_code}")
except:
    print("✗ Локальный сервер не запущен")
    print("Запускаем сервер...")
    # Запускаем сервер в отдельном потоке
    server_thread = threading.Thread(target=start_server)
    server_thread.daemon = True
    server_thread.start()
    time.sleep(3)
    print("Сервер должен быть запущен")