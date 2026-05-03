# board/views.py
import jwt
from datetime import datetime, timedelta
from django.conf import settings
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import viewsets, status
from .models import User, AccessRule, Role
from .serializers import UserSerializer, AccessRuleSerializer
from .permissions import RBACPermission
from rest_framework.permissions import AllowAny


# Auth View
class LoginView(APIView):
    permission_classes = [AllowAny]
    def post(self, request):
        email = request.data.get('email')
        password = request.data.get('password')
        user = User.objects.filter(email=email, is_active=True).first()

        if user and user.check_password(password):
            token = jwt.encode({
                'user_id': user.id,
                'exp': datetime.utcnow() + timedelta(hours=24)
            }, settings.SECRET_KEY, algorithm='HS256')
            return Response({'token': token})
        return Response({'error': 'Invalid credentials'}, status=401)


class UserViewSet(viewsets.ModelViewSet):
    permission_classes = [AllowAny]
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [RBACPermission]
    business_element = 'user_management'
    def destroy(self, request, *args, **kwargs):
        user = self.get_object()
        user.is_active = False
        user.save()
        return Response(status=status.HTTP_204_NO_CONTENT)


class SignupView(APIView):
    permission_classes = [AllowAny]
    def post(self, request):
        email = request.data.get('email')
        password = request.data.get('password')
        first_name = request.data.get('first_name', '')
        last_name = request.data.get('last_name', '')

        if User.objects.filter(email=email).exists():
            return Response({'error': 'User already exists'}, status=400)

        student_role = Role.objects.filter(name='student').first()

        user = User.objects.create_user(
            email=email,
            password=password,
            first_name=first_name,
            last_name=last_name,
            role=student_role
        )
        return Response({'message': 'User created successfully'}, status=201)