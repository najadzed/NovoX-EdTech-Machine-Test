from httpcore import request
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Course, Level
from .serializers import CourseSerializer, LevelSerializer, UserSerializer
from django.contrib.auth.models import User
from lms.settings import AUTH_USER_MODEL
from django.contrib.auth import authenticate, login

@api_view(['POST'])
def login_view(request):
    username = request.data.get("username")
    password = request.data.get("password")
    user = authenticate(username=username, password=password)
    if user:
        login(request, user)
        return Response({
        "success": True,
        "role": user.role,
        "username": user.username
        })
    return Response({"success": False}, status=401)

def list_users(request):
    users = User.objects.all()
    serializer = UserSerializer(users, many=True)
    return Response(serializer.data)


@api_view(['POST'])
def add_course(request):
    if request.user.role != 'admin':
        return Response({'error': 'Not allowed'})
    serializer = CourseSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)

@api_view(['GET'])
def list_courses(request):
    courses = Course.objects.all()
    serializer = CourseSerializer(courses, many=True)
    return Response(serializer.data)

@api_view(['POST'])
def add_level(request):
    if request.user.role != 'admin':
        return Response({'error': 'Not allowed'})
    serializer = LevelSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)

@api_view(['GET'])
def list_levels(request, course_id):
    levels = Level.objects.filter(course_id=course_id)
    serializer = LevelSerializer(levels, many=True)
    return Response(serializer.data)
