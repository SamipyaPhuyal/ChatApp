from django.shortcuts import render
from rest_framework.views import APIView
from .api.serializers import RegistrationSerializer
from rest_framework.response import Response
from .models import User
# Create your views here.
class UserRegistration(APIView):
    def post(self,request):
        serializer=RegistrationSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        else:
            return Response(serializer.errors)