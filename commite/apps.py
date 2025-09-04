from django.apps import AppConfig

class CommiteConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'commite'

    def ready(self):
        import commite.Signal