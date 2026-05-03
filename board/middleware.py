# board/middleware.py
import jwt
from django.conf import settings
from django.contrib.auth.models import AnonymousUser

from .models import User


class SimpleJWTMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        auth_header = request.headers.get('Authorization', '')
        request.user = AnonymousUser()

        if 'Bearer ' in auth_header:
            token = auth_header.split('Bearer ')[-1]
            try:
                payload = jwt.decode(token, settings.SECRET_KEY, algorithms=['HS256'])
                user = User.objects.get(id=payload['user_id'], is_active=True)

                request.user = user
                request._cached_user = user
                request.META['AUTH_USER'] = user

                print(f"DEBUG MW: Authenticated {user.email}")
            except Exception as e:
                print(f"DEBUG MW ERROR: {e}")

        return self.get_response(request)
