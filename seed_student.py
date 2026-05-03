import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'homework_manager.settings')
django.setup()

from board.models import Role, BusinessElement, AccessRule

student_role, _ = Role.objects.get_or_create(name='student')

homework_el, _ = BusinessElement.objects.get_or_create(name='homework')
user_el, _ = BusinessElement.objects.get_or_create(name='user_management')

AccessRule.objects.update_or_create(
    role=student_role,
    element=homework_el,
    defaults={
        'can_read': True,
        'can_read_all': False,
        'can_create': False,
        'can_update': False,
        'can_delete': False,
    }
)

AccessRule.objects.update_or_create(
    role=student_role,
    element=user_el,
    defaults={
        'can_read': False,
        'can_read_all': False,
        'can_create': False,
        'can_update': True,
        'can_delete': True,
    }
)

grades_el, _ = BusinessElement.objects.get_or_create(name='grades')

AccessRule.objects.update_or_create(
    role=student_role,
    element=grades_el,
    defaults={
        'can_read': True,
        'can_read_all': False,
        'can_create': False,
        'can_update': False,
        'can_delete': False,
    }
)

print("Настройки прав для студента успешно применены!")
