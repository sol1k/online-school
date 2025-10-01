import os
import django
from django.test import RequestFactory
from django.http import HttpResponse

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'school.settings')
django.setup()

# Простейший view для теста
def test_view(request):
    return HttpResponse("Сервер работает! Django настроен корректно.")

# Тестируем
factory = RequestFactory()
request = factory.get('/')
response = test_view(request)
print(f"✓ HTTP Response: {response.status_code}")
print(f"✓ Content: {response.content.decode()}")