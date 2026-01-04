"""
Сигналы Django для автоматического создания Progress при создании пользователя.
Это гарантирует, что у каждого пользователя будет запись прогресса.
"""
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from .models import Progress


@receiver(post_save, sender=User)
def create_user_progress(sender, instance, created, **kwargs):
    """
    Автоматически создает запись Progress при создании нового пользователя.
    """
    if created:
        Progress.objects.create(user=instance)


@receiver(post_save, sender=User)
def save_user_progress(sender, instance, **kwargs):
    """
    Сохраняет Progress при сохранении пользователя (если нужно).
    """
    if hasattr(instance, 'progress'):
        instance.progress.save()

