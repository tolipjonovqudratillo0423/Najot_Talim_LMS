from django.contrib import admin
from .models import Course, Lesson, Task, Assignment, Progress


# Регистрация моделей в админ-панели Django
# Это позволяет управлять данными через веб-интерфейс /admin/

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    """
    Настройка отображения модели Course в админ-панели.
    """
    list_display = ('title', 'created_at')  # Какие поля показывать в списке
    list_filter = ('created_at',)  # Фильтры справа
    search_fields = ('title', 'description')  # Поиск по полям
    ordering = ('-created_at',)  # Сортировка


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    """
    Настройка отображения модели Lesson в админ-панели.
    """
    list_display = ('title', 'course', 'order', 'has_video', 'created_at')
    list_filter = ('course', 'created_at')
    search_fields = ('title', 'description')
    ordering = ('course', 'order')
    fieldsets = (
        ('Main information', {
            'fields': ('course', 'title', 'description', 'order')
        }),
        ('Video', {
            'fields': ('video_url',),
            'description': 'Paste a video link (YouTube, Vimeo, etc.)'
        }),
    )
    
    def has_video(self, obj):
        """Returns True if the lesson has a video URL."""
        return bool(obj.video_url)
    has_video.boolean = True
    has_video.short_description = 'Has video'


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    """
    Настройка отображения модели Task в админ-панели.
    """
    list_display = ('title', 'lesson', 'order', 'created_at')
    list_filter = ('lesson__course', 'created_at')
    search_fields = ('title', 'description')
    ordering = ('lesson', 'order')


@admin.register(Assignment)
class AssignmentAdmin(admin.ModelAdmin):
    """
    Настройка отображения модели Assignment в админ-панели.
    Здесь можно проверять и менять статус заданий.
    """
    list_display = ('user', 'task', 'status', 'submitted_at', 'updated_at')
    list_filter = ('status', 'submitted_at')
    search_fields = ('user__username', 'task__title', 'content')
    readonly_fields = ('submitted_at', 'updated_at')  # Эти поля нельзя редактировать
    ordering = ('-submitted_at',)
    
    # Группировка полей в форме редактирования
    fieldsets = (
        ('Main information', {
            'fields': ('user', 'task', 'status')
        }),
        ('Solution', {
            'fields': ('content',)
        }),
        ('Dates', {
            'fields': ('submitted_at', 'updated_at')
        }),
    )


@admin.register(Progress)
class ProgressAdmin(admin.ModelAdmin):
    """
    Настройка отображения модели Progress в админ-панели.
    """
    list_display = ('user', 'streak', 'total_completed_tasks', 'last_activity_date')
    list_filter = ('streak', 'last_activity_date')
    search_fields = ('user__username',)
    filter_horizontal = ('completed_lessons',)  # Удобный виджет для Many-to-Many полей
    readonly_fields = ('last_activity_date',)
