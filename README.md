# Najot LMS - Smart Learning Companion

Учебный проект для хакатона - полноценная система управления обучением (LMS) на Django.

## 📋 Описание проекта

Najot LMS - это система управления обучением, которая позволяет:
- Регистрироваться и входить в систему
- Просматривать курсы и уроки
- Выполнять задания
- Отслеживать свой прогресс обучения
- Видеть статистику (серия дней, пройденные уроки и т.д.)

## 🛠 Технологический стек

- **Django 6.0** (без DRF)
- **SQLite** (база данных)
- **Django Templates** (шаблонизатор)
- **Django Auth** (аутентификация пользователей)

## 📁 Структура проекта

```
najot_lms/
├── core/                    # Основное приложение
│   ├── models.py           # Модели данных (Course, Lesson, Task, Assignment, Progress)
│   ├── views.py            # Представления (views)
│   ├── urls.py             # URL маршруты приложения
│   ├── forms.py            # Формы (регистрация, вход, отправка заданий)
│   ├── admin.py            # Настройка админ-панели
│   ├── templates/          # HTML шаблоны
│   │   ├── base.html
│   │   ├── register.html
│   │   ├── login.html
│   │   ├── dashboard.html
│   │   ├── lesson.html
│   │   ├── assignment.html
│   │   └── progress.html
│   └── static/
│       └── style.css       # CSS стили
├── najot_lms/              # Настройки проекта
│   ├── settings.py        # Конфигурация Django
│   └── urls.py            # Главные URL маршруты
└── manage.py              # Управляющий скрипт Django
```

## 🚀 Установка и настройка

### Шаг 1: Активация виртуального окружения

Если у вас уже есть виртуальное окружение, активируйте его:

```bash
# Linux/Mac
source env/bin/activate

# Windows
env\Scripts\activate
```

### Шаг 2: Установка зависимостей

Убедитесь, что Django установлен:

```bash
pip install django
```

### Шаг 3: Применение миграций

Миграции создают структуру базы данных на основе моделей:

```bash
cd najot_lms
python manage.py makemigrations
python manage.py migrate
```

**Что делают эти команды:**
- `makemigrations` - создает файлы миграций на основе изменений в моделях
- `migrate` - применяет миграции к базе данных (создает таблицы)

### Шаг 4: Создание суперпользователя

Суперпользователь нужен для доступа к админ-панели Django:

```bash
python manage.py createsuperuser
```

Вам будет предложено ввести:
- Имя пользователя (username)
- Email (можно оставить пустым)
- Пароль (будет скрыт при вводе)

**Пример:**
```
Username: admin
Email address: admin@example.com
Password: ********
Password (again): ********
Superuser created successfully.
```

### Шаг 5: Запуск сервера разработки

```bash
python manage.py runserver
```

Сервер запустится на `http://127.0.0.1:8000/`

## 📝 Создание тестовых данных

### Через админ-панель (рекомендуется)

1. Откройте `http://127.0.0.1:8000/admin/`
2. Войдите с учетными данными суперпользователя
3. Создайте:
   - **Курс** (Course) - например, "Основы Python"
   - **Урок** (Lesson) - например, "Введение в Python", привязанный к курсу
   - **Задание** (Task) - например, "Написать первую программу", привязанное к уроку

### Через Django shell (альтернативный способ)

```bash
python manage.py shell
```

Затем выполните:

```python
from core.models import Course, Lesson, Task
from django.contrib.auth.models import User

# Создаем курс
course = Course.objects.create(
    title="Основы Python",
    description="Изучение основ программирования на Python"
)

# Создаем урок
lesson = Lesson.objects.create(
    course=course,
    title="Введение в Python",
    description="Первый урок курса",
    order=1
)

# Создаем задание
task = Task.objects.create(
    lesson=lesson,
    title="Написать первую программу",
    description="Создайте программу, которая выводит 'Hello, World!'",
    order=1
)

print("Данные созданы успешно!")
exit()
```

## 🧪 Проверка работы приложения

### Полный пользовательский путь:

1. **Регистрация:**
   - Перейдите на `http://127.0.0.1:8000/register/`
   - Заполните форму и создайте аккаунт
   - После регистрации вы автоматически войдете в систему

2. **Вход (если вышли):**
   - Перейдите на `http://127.0.0.1:8000/login/`
   - Введите логин и пароль

3. **Dashboard (главная страница):**
   - После входа вы попадете на `http://127.0.0.1:8000/dashboard/`
   - Здесь видны все курсы и ваша статистика

4. **Просмотр урока:**
   - Нажмите "Начать курс" на карточке курса
   - Или перейдите на `http://127.0.0.1:8000/lesson/<id урока>/`

5. **Выполнение задания:**
   - На странице урока нажмите "Выполнить задание"
   - Заполните форму с решением
   - Отправьте на проверку

6. **Просмотр прогресса:**
   - Перейдите на `http://127.0.0.1:8000/progress/`
   - Здесь видна вся статистика вашего обучения

## 🎨 Подключение готовых HTML/CSS шаблонов

### Вариант 1: Замена существующих шаблонов

1. **Найдите готовый шаблон** (например, на Bootstrap, Tailwind CSS и т.д.)

2. **Скопируйте HTML структуру:**
   - Откройте файл шаблона (например, `core/templates/dashboard.html`)
   - Замените HTML код, но **сохраните Django теги**:
     - `{% extends 'base.html' %}`
     - `{% block content %}...{% endblock %}`
     - `{% url 'dashboard' %}`
     - `{{ variable }}`
     - `{% for item in items %}...{% endfor %}`

3. **Пример замены:**
   ```html
   <!-- БЫЛО (простой HTML) -->
   <div class="course-card">
       <h3>{{ course.title }}</h3>
   </div>
   
   <!-- СТАЛО (с Bootstrap) -->
   <div class="card">
       <div class="card-body">
           <h5 class="card-title">{{ course.title }}</h5>
       </div>
   </div>
   ```

### Вариант 2: Подключение CSS фреймворка

1. **Скачайте CSS файлы** (например, Bootstrap):
   ```bash
   # Создайте папку для внешних библиотек
   mkdir -p najot_lms/core/static/vendor
   
   # Скачайте Bootstrap или другой фреймворк
   # Или используйте CDN в base.html
   ```

2. **Подключите в `base.html`:**
   ```html
   <!-- В секции <head> -->
   <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
   
   <!-- В конце <body> -->
   <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>
   ```

3. **Используйте классы фреймворка в шаблонах:**
   ```html
   <div class="container">
       <div class="row">
           <div class="col-md-6">
               {{ course.title }}
           </div>
       </div>
   </div>
   ```

### Вариант 3: Замена всего дизайна

1. **Создайте новую папку для шаблонов:**
   ```bash
   mkdir -p najot_lms/core/templates/new_design
   ```

2. **Скопируйте готовые HTML файлы** в эту папку

3. **Адаптируйте под Django:**
   - Замените статические пути на `{% static 'path/to/file.css' %}`
   - Замените ссылки на `{% url 'view_name' %}`
   - Добавьте блоки `{% block content %}`

4. **Обновите views.py**, чтобы использовать новые шаблоны:
   ```python
   return render(request, 'new_design/dashboard.html', context)
   ```

## 📂 Работа со статическими файлами (CSS, JS, изображения)

### Где хранить статические файлы:

1. **В приложении** (рекомендуется для небольших проектов):
   ```
   core/static/style.css
   core/static/js/script.js
   core/static/images/logo.png
   ```

2. **В корне проекта** (для общих файлов):
   ```
   najot_lms/static/style.css
   ```

### Как подключить в шаблоне:

```html
{% load static %}

<!-- CSS -->
<link rel="stylesheet" href="{% static 'style.css' %}">

<!-- JavaScript -->
<script src="{% static 'js/script.js' %}"></script>

<!-- Изображение -->
<img src="{% static 'images/logo.png' %}" alt="Logo">
```

### Если статические файлы не отображаются:

1. **Проверьте настройки в `settings.py`:**
   ```python
   STATIC_URL = 'static/'
   STATICFILES_DIRS = [
       BASE_DIR / 'static',
   ]
   ```

2. **В режиме разработки** Django автоматически обслуживает статические файлы

3. **В production** нужно выполнить:
   ```bash
   python manage.py collectstatic
   ```

4. **Проверьте путь к файлу:**
   - Файл должен быть в `core/static/style.css`
   - В шаблоне: `{% static 'style.css' %}` (без `core/static/`)

5. **Очистите кэш браузера** (Ctrl+F5)

## 🔧 Основные команды Django

```bash
# Создать миграции
python manage.py makemigrations

# Применить миграции
python manage.py migrate

# Создать суперпользователя
python manage.py createsuperuser

# Запустить сервер
python manage.py runserver

# Запустить Django shell (интерактивная консоль)
python manage.py shell

# Собрать статические файлы (для production)
python manage.py collectstatic
```

## 📚 Модели данных

### Course (Курс)
- `title` - название курса
- `description` - описание
- `created_at` - дата создания

### Lesson (Урок)
- `course` - связь с курсом
- `title` - название урока
- `description` - описание
- `order` - порядок урока

### Task (Задание)
- `lesson` - связь с уроком
- `title` - название задания
- `description` - описание задания
- `order` - порядок задания

### Assignment (Выполненное задание)
- `task` - связь с заданием
- `user` - пользователь
- `content` - решение задания
- `status` - статус (pending, completed, rejected)
- `submitted_at` - дата отправки

### Progress (Прогресс)
- `user` - пользователь (OneToOne)
- `completed_lessons` - пройденные уроки (ManyToMany)
- `streak` - серия дней
- `last_activity_date` - дата последней активности
- `total_completed_tasks` - всего выполнено заданий

## 🐛 Решение проблем

### Проблема: "TemplateDoesNotExist"

**Решение:**
- Убедитесь, что файл находится в `core/templates/`
- Проверьте, что в `settings.py` есть `'core.apps.CoreConfig'` в `INSTALLED_APPS`
- Проверьте правильность имени файла в `render(request, 'template_name.html')`

### Проблема: Статические файлы не загружаются

**Решение:**
- Проверьте, что файл в `core/static/`
- Убедитесь, что в шаблоне есть `{% load static %}`
- Перезапустите сервер разработки

### Проблема: "NoReverseMatch"

**Решение:**
- Проверьте, что в `urls.py` есть маршрут с `name='view_name'`
- Убедитесь, что используете правильное имя в `{% url 'view_name' %}`

### Проблема: Миграции не применяются

**Решение:**
```bash
# Удалите файлы миграций (кроме __init__.py)
rm core/migrations/0*.py

# Создайте миграции заново
python manage.py makemigrations

# Примените их
python manage.py migrate
```

## 📖 Полезные ссылки

- [Документация Django](https://docs.djangoproject.com/)
- [Django Tutorial](https://docs.djangoproject.com/en/stable/intro/tutorial01/)
- [Django Templates](https://docs.djangoproject.com/en/stable/topics/templates/)
- [Django Static Files](https://docs.djangoproject.com/en/stable/howto/static-files/)

## 👨‍💻 Автор

Проект создан для учебных целей в рамках хакатона.

## 📝 Лицензия

Учебный проект - используйте свободно для обучения.

---

**Удачи в разработке! 🚀**

