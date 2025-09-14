from django.urls import path
from . import views

urlpatterns = [
    path('<int:course_pk>/modules/<int:module_order>/', views.challenge_detail, name='challenge_detail'),
]

