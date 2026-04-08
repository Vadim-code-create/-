from django.contrib import admin
from django.urls import path
from django.views.generic import TemplateView
from blog import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('post/<int:post_id>/', views.post_detail, name='post_detail'),
    path('accounts/login/', views.CustomLoginView.as_view(), name='login'),
    path('accounts/logout/', views.custom_logout, name='logout'),
    path('register/', views.register, name='register'),
    path('students/', TemplateView.as_view(template_name='data/LAB3.html'), name='students'),
]