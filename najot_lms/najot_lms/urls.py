"""
URL configuration for najot_lms project.

Это главный файл URL конфигурации проекта.
Здесь подключаются URL маршруты из приложений.
"""
from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required

# Функция для перенаправления корневого URL
def home_redirect(request):
    """Перенаправляет на dashboard, если пользователь авторизован, иначе на login"""
    if request.user.is_authenticated:
        return redirect('dashboard')
    return redirect('login')

# Главные URL маршруты проекта
urlpatterns = [
    # Админ-панель Django: /admin/
    path('admin/', admin.site.urls),
    
    # Подключаем URL маршруты из приложения core
    # Все URL из core/urls.py будут доступны с префиксом '' (корень сайта)
    # Например: /login/, /register/, /dashboard/ и т.д.
    path('', include('core.urls')),
    
    # Перенаправление корневого URL
    path('', home_redirect, name='home'),
]
