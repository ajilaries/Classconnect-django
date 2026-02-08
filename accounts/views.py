from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import RegisterSerializer

class RegisterView(APIView):
    permission_classes = []

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "User registered successfully"}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
from django.shortcuts import render, redirect
from django.contrib.auth import get_user_model

User = get_user_model()

def register_page(request):
    if request.method == 'POST':
        email = request.POST['email']
        password = request.POST['password']

        User.objects.create_user(
            username=email,
            email=email,
            password=password
        )
        return redirect('/login/')

    return render(request, 'accounts/register.html')
