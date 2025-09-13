from django.contrib.auth import authenticate
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import render
from rest_framework import generics
from .models import customUser
from .serializers import UserSerializer

class RegisterView(generics.CreateAPIView):
    queryset = customUser.objects.all()
    serializer_class = UserSerializer


# Create your views here.
class LoginView(APIView):
    def post(self, request):
        email = request.data.get("email")
        password = request.data.get("password")

        user = authenticate(request, username=email, password=password)

        if user is not None:
            # Return basic info (you can add JWT later if you want tokens)
            return Response({
                "success": True,
                "message": "Login successful",
                "user": {
                    "id": user.id,
                    "name": user.get_full_name(),
                    "email": user.email,
                    "role": user.role,   # donor / ngo
                }
            }, status=status.HTTP_200_OK)
        else:
            return Response({
                "success": False,
                "message": "Invalid email or password"
            }, status=status.HTTP_401_UNAUTHORIZED)