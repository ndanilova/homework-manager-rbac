import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'homework_manager.settings')
django.setup()

from board.models import Role, BusinessElement, AccessRule, User

admin_role, _ = Role.objects.get_or_create(name='admin')
student_role, _ = Role.objects.get_or_create(name='student')

elements = [
    'grades',
    'homework',
    'user_management',
    'system_access_control'
]

for el_name in elements:
    BusinessElement.objects.get_or_create(name=el_name)

for el_name in elements:
    element = BusinessElement.objects.get(name=el_name)
    AccessRule.objects.update_or_create(
        role=admin_role,
        element=element,
        defaults={
            'can_read': True,
            'can_read_all': True,
            'can_create': True,
            'can_update': True,
            'can_update_all': True,
            'can_delete': True,
            'can_delete_all': True,
        }
    )

admin_user = User.objects.filter(email='admin@school.com').first()
if not admin_user:
    User.objects.create_user(
        email='admin@school.com',
        password='123',
        role=admin_role,
        first_name='Admin',
        last_name='User'
    )
    print("Admin created!")
else:
    admin_user.role = admin_role
    admin_user.save()
    print("Admin role updated!")

print("--- Настройки для АДМИНА применены успешно ---")
