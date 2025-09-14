from django.urls import path
from . import views

urlpatterns = [
    path('hint/<int:challenge_id>/', views.hint, name='hint'),
    path('test/<int:challenge_id>/', views.test_code, name='test_code'),
]
