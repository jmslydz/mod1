from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('student-info/', views.get_student_info, name='student_info'),
    path('route/', views.route_request, name='route_request'),
]
