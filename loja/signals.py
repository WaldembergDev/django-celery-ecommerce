from django.dispatch import receiver
from django.db.models.signals import post_save
from .models import Pedido
from core.models import CustomUser
from .tasks import enviar_email

@receiver(post_save, sender=Pedido)
def enviar_pedido_email(sender, instance, created, **kwargs):
    enviar_email.delay(instance.id, [instance.usuario.email])