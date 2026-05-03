# board/serializers.py
from rest_framework import serializers

from .models import User, AccessRule


class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['id', 'email', 'first_name', 'last_name', 'password', 'role', 'is_active']

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)


class AccessRuleSerializer(serializers.ModelSerializer):
    class Meta:
        model = AccessRule
        fields = '__all__'
