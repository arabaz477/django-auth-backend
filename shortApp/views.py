from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework import status
from .serializers import RegisterSerializer
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework.permissions import AllowAny,IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated,AllowAny




class LogoutAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        try:
            refresh_token = request.data.get('refresh')

            token = RefreshToken(refresh_token)

            token.blacklist()

            return Response({
                "message": "Logout Successfully"
            }, status=status.HTTP_200_OK)

        except Exception:

            return Response({
                "error": "Invalid refresh token"
            }, status=status.HTTP_400_BAD_REQUEST)


class HomeAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        user = request.user

        return Response({
            "message": "Welcome to Home Page",
            "user": user.username,
            "email": user.email,
            "status": "Authenticated User",
            "features": [
                "View Profile",
                "Update Profile",
                "Change Password",
                "Logout"
            ]
        })



class ProfileAPIView(APIView):
    permission_classes=[IsAuthenticated]

    def get(self,request):
        user=request.user
        data={
            "first_name":user.first_name,
            "last_name":user.last_name,
            "username":user.username,
            "email":user.email
        }
        return Response({"message":"Profile fatched successfully","user":data})
    
class LoginAPIView(TokenObtainPairView):
    permission_classes = [AllowAny]


class RegisterAPIView(APIView):
    def post(self,request):
        serializer=RegisterSerializer(data=request.data)
        if serializer.is_valid():
            user=serializer.save()
            return Response({"message":"User created successfully"},status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)