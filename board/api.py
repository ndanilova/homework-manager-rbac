# board/api.py
from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import AccessRule
from .permissions import RBACPermission
from .serializers import AccessRuleSerializer


class HomeworkMockView(APIView):
    permission_classes = [RBACPermission]
    business_element = 'homework'

    def get(self, request):
        mock_data = [
            {"id": 1, "title": "Алгебра: Логарифмы", "due_date": "2026-05-10"},
            {"id": 2, "title": "История: Реформы Петра I", "due_date": "2026-05-12"},
        ]
        return Response(mock_data)


class GradesMockView(APIView):
    permission_classes = [RBACPermission]
    business_element = 'grades'

    def get(self, request):
        return Response({"subject": "Math", "grades": [5, 4, 5, 3]})


class AccessRuleViewSet(viewsets.ModelViewSet):
    queryset = AccessRule.objects.all()
    serializer_class = AccessRuleSerializer
    permission_classes = [RBACPermission]
    business_element = 'system_access_control'
