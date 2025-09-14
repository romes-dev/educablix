from django.urls import path
from . import views

urlpatterns = [
    path('checkout/<int:pk>/', views.checkout, name='checkout'),
    path('fake-gateway/<int:payment_id>/', views.fake_gateway, name='fake_gateway'),
    path('pagseguro/webhook/', views.pagseguro_webhook, name='pagseguro_webhook'),
]

