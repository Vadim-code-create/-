from django.contrib import admin
from django.urls import path, include
from blog import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('post/<int:post_id>/', views.post_detail, name='post_detail'),
    path('accounts/', include('django.contrib.auth.urls')),  # вход/выход
    path('register/', views.register, name='register'),
]