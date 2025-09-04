from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import ValidationCredit
from .notifications import notify_next_validateur

@receiver(post_save, sender=ValidationCredit)
def trigger_next_notification(sender, instance, created, **kwargs):
    if created:
        notify_next_validateur(instance.credit, instance.validateur)
