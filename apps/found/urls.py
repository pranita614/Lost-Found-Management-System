from django.urls import path 
from . import views

app_name = "Found"

urlpatterns = [
    path('',views.itemFound , name="found"),
]
