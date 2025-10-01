import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'school.settings')
django.setup()

from accounts.models import User

print("Проверка базы данных...")
print(f"Всего пользователей: {User.objects.count()}")

admin_users = User.objects.filter(role='admin')
print(f"Администраторов: {admin_users.count()}")

for user in admin_users:
    print(f"- {user.username} ({user.get_full_name()})")

print("✓ Проверка завершена!")