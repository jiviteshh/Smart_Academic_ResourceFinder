"""
URL configuration for smart_academic_finder project.
"""
from django.contrib import admin
from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('search/', views.search_view, name='search'),
    path('bookmarks/', views.bookmarks, name='bookmarks'),
    path('add-bookmark/', views.add_bookmark, name='add_bookmark'),
    path('remove-bookmark/', views.remove_bookmark, name='remove_bookmark'),
    path('login/', auth_views.LoginView.as_view(), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('register/', views.register_view, name='register'),
]
