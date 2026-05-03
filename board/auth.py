# board/auth.py
from rest_framework import authentication


class MiddlewareBridgeAuthentication(authentication.BaseAuthentication):
    def authenticate(self, request):
        user = getattr(request._request, 'user', None)

        if user and user.is_authenticated:
            return (user, None)

        return None
