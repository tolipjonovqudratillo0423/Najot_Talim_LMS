from django.apps import AppConfig


class CoreConfig(AppConfig):
    name = 'core'

    def ready(self):
        """
        Импортируем сигналы при запуске приложения.
        Это нужно для автоматического создания Progress при регистрации.
        """
        import core.signals