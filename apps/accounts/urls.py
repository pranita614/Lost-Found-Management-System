from django.urls import path ,include
from . import views

app_name = "accounts"

urlpatterns = [
    path('',views.user_login , name="user_login"),
    path('register/',views.user_register,name="user_register"),
    path('waiting-verification/', views.waiting_verification, name='waiting_verification'),
    path('resend-verification/', views.resend_verification, name='resend_verification'),
    path('verify-email/<str:token>/', views.verify_email, name='verify_email'),
    path('contact/', views.contact, name='contact'),
]