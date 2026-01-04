from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class Course(models.Model):
    title = models.CharField(max_length=200, verbose_name="Course title")
    description = models.TextField(verbose_name="Course description")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Created at")
    
    class Meta:
        verbose_name = "Course"
        verbose_name_plural = "Courses"
        ordering = ['-created_at'] 
    def __str__(self):
        return self.title


class Lesson(models.Model):
    course = models.ForeignKey(
        Course, 
        on_delete=models.CASCADE, 
        related_name='lessons',
        verbose_name="Course"
    )
    title = models.CharField(max_length=200, verbose_name="Lesson title")
    description = models.TextField(verbose_name="Lesson description")
    video_url = models.URLField(blank=True, null=True, verbose_name="Video URL") 
    order = models.IntegerField(default=0, verbose_name="Lesson order")  
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Created at")
    
    class Meta:
        verbose_name = "Lesson"
        verbose_name_plural = "Lessons"
        ordering = ['order', 'created_at']
    
    def __str__(self):
        return f"{self.course.title} - {self.title}"


class Task(models.Model):
    lesson = models.ForeignKey(
        Lesson, 
        on_delete=models.CASCADE, 
        related_name='tasks',
        verbose_name="Lesson"
    )
    title = models.CharField(max_length=200, verbose_name="Task title")
    description = models.TextField(verbose_name="Task description")
    order = models.IntegerField(default=0, verbose_name="Task order")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Created at")
    
    class Meta:
        verbose_name = "Task"
        verbose_name_plural = "Tasks"
        ordering = ['order', 'created_at']
    
    def __str__(self):
        return f"{self.lesson.title} - {self.title}"


class Assignment(models.Model):
    
    STATUS_CHOICES = [
        ('pending', 'Pending review'),
        ('completed', 'Completed'),
        ('rejected', 'Rejected'),
    ]
    
    task = models.ForeignKey(
        Task, 
        on_delete=models.CASCADE, 
        related_name='assignments',
        verbose_name="Task"
    )
    user = models.ForeignKey(
        User, 
        on_delete=models.CASCADE, 
        related_name='assignments',
        verbose_name="User"
    )
    content = models.TextField(verbose_name="Solution") 
    status = models.CharField(
        max_length=20, 
        choices=STATUS_CHOICES, 
        default='pending',
        verbose_name="Status"
    )
    submitted_at = models.DateTimeField(auto_now_add=True, verbose_name="Submitted at")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Updated at")
    
    class Meta:
        verbose_name = "Assignment"
        verbose_name_plural = "Assignments"
        ordering = ['-submitted_at']
        
        unique_together = ['task', 'user']
    
    def __str__(self):
        return f"{self.user.username} - {self.task.title} ({self.get_status_display()})"


class Progress(models.Model):
    user = models.OneToOneField(
        User, 
        on_delete=models.CASCADE, 
        related_name='progress',
        verbose_name="User"
    )
    # Множество пройденных уроков (Many-to-Many связь)
    completed_lessons = models.ManyToManyField(
        Lesson, 
        blank=True, 
        related_name='completed_by',
        verbose_name="Completed lessons"
    )
    streak = models.IntegerField(default=0, verbose_name="Streak")  # Количество дней подряд
    last_activity_date = models.DateField(null=True, blank=True, verbose_name="Last activity date")
    total_completed_tasks = models.IntegerField(default=0, verbose_name="Total completed tasks")
    
    class Meta:
        verbose_name = "Progress"
        verbose_name_plural = "Progress"
    
    def __str__(self):
        return f"Progress {self.user.username}"
    
    def update_streak(self):
        """
        Обновляет серию дней (streak).
        Если пользователь активен сегодня - увеличиваем streak.
        Если прошло больше 1 дня - сбрасываем streak.
        """
        today = timezone.now().date()
        
        if self.last_activity_date is None:
            # Первая активность
            self.streak = 1
            self.last_activity_date = today
        elif self.last_activity_date == today:
            # Уже активен сегодня - ничего не меняем
            pass
        elif (today - self.last_activity_date).days == 1:
            # Активен вчера - продолжаем серию
            self.streak += 1
            self.last_activity_date = today
        else:
            # Пропустил день(и) - сбрасываем серию
            self.streak = 1
            self.last_activity_date = today
        
        self.save()
