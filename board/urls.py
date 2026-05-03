# board/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import UserViewSet, LoginView, SignupView
from .api import AccessRuleViewSet, GradesMockView, HomeworkMockView

router = DefaultRouter()
router.register(r'users', UserViewSet, basename='user')
router.register(r'rules', AccessRuleViewSet, basename='rule')

urlpatterns = [
    path('api/login/', LoginView.as_view(), name='api_login'),
    path('api/signup/', SignupView.as_view(), name='api_signup'),

    path('api/homework/', HomeworkMockView.as_view(), name='homework_mock'),
    path('api/grades/', GradesMockView.as_view(), name='grades_mock'),

    path('api/', include(router.urls)),
]
