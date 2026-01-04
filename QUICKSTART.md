# 🚀 Быстрый старт - Najot LMS

## Шаг 1: Активация окружения и переход в папку проекта

```bash
# Активируйте виртуальное окружение
source env/bin/activate  # Linux/Mac
# или
env\Scripts\activate  # Windows

# Перейдите в папку проекта
cd najot_lms
```

## Шаг 2: Применение миграций

```bash
python manage.py makemigrations
python manage.py migrate
```

## Шаг 3: Создание суперпользователя

```bash
python manage.py createsuperuser
```

Введите:
- Username: `admin`
- Password: `admin123` (или любой другой)

## Шаг 4: Запуск сервера

```bash
python manage.py runserver
```

Откройте браузер: `http://127.0.0.1:8000/`

## Шаг 5: Создание тестовых данных

1. Откройте админ-панель: `http://127.0.0.1:8000/admin/`
2. Войдите с учетными данными суперпользователя
3. Создайте:
   - **Course** (Курс) → "Основы Python"
   - **Lesson** (Урок) → "Введение в Python" (привязать к курсу)
   - **Task** (Задание) → "Написать Hello World" (привязать к уроку)

## Шаг 6: Тестирование

1. Зарегистрируйтесь: `http://127.0.0.1:8000/register/`
2. Войдите: `http://127.0.0.1:8000/login/`
3. Откройте Dashboard: `http://127.0.0.1:8000/dashboard/`
4. Начните курс и выполните задание!

---

**Готово! 🎉**

Подробная документация в файле `README.md`

