from django.urls import path
from . import views

# URL маршруты для приложения core
# Каждый path связывает URL с функцией-представлением (view)
urlpatterns = [
    # Регистрация: /register/
    path('register/', views.register_view, name='register'),
    
    # Вход: /login/
    path('login/', views.login_view, name='login'),
    
    # Выход: /logout/
    path('logout/', views.logout_view, name='logout'),
    
    # Главная страница (Dashboard): /dashboard/
    path('dashboard/', views.dashboard_view, name='dashboard'),
    
    # Просмотр урока: /lesson/<id урока>/
    # Например: /lesson/1/
    path('lesson/<int:lesson_id>/', views.lesson_view, name='lesson'),
    
    # Отправка задания: /assignment/<id задания>/
    # Например: /assignment/5/
    path('assignment/<int:task_id>/', views.submit_assignment_view, name='submit_assignment'),
    
    # Страница всех заданий: /assignments/
    path('assignments/', views.assignments_view, name='assignments'),
    
    # Страница прогресса: /progress/
    path('progress/', views.progress_view, name='progress'),
]

