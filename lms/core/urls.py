from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.login_view),
    path('courses/', views.list_courses),
    path('courses/add/', views.add_course),
    path('levels/add/', views.add_level),
    path('levels/<int:course_id>/', views.list_levels),
]
