from django.contrib import admin
from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView
from . import views, auth_views

urlpatterns = [
    path('register/', auth_views.register, name='register'),
    path('login/', TokenObtainPairView.as_view(), name='login'),
    path('todos/', views.list_create_todo, name='list_create_todo'),
    path('todos/<int:id>/', views.todos_by_id, name='put_get_todos_by_id'),
]