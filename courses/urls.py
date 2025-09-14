from django.urls import path
from . import views

urlpatterns = [
    path('courses/', views.course_list, name='course_list'),
    path('courses/<int:pk>/', views.course_detail, name='course_detail'),
    path('courses/<int:pk>/enroll/', views.enroll, name='enroll'),
    path('courses/<int:course_pk>/modules/<int:module_order>/', views.module_detail, name='module_detail'),
]
