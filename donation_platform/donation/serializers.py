from rest_framework import serializers
from .models import customUser

class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = customUser
        fields = ['id', 'username', 'email', 'password', 'role', 
                  'ngo_name', 'registration_number', 'contact_person', 'address']

    def create(self, validated_data):
        password = validated_data.pop('password')
        user = customUser(**validated_data)
        user.set_password(password)
        user.save()
        return user
