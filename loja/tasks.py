from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings
from .models import Pedido
from django.db.models import Q
from datetime import timedelta
from django.utils import timezone

# @shared_task(bind=True)
# def send_mail(produto_id, message: str, recipient_list):
#     pass

@shared_task(bind=True)
def enviar_email(self, produto_id, recipient_list):
    subject = f'Pedido {produto_id} realizado.'
    message = f'O pedido de número {produto_id} foi realizado em nosso site. Aguardamos a realização do pagamento'
    from_email = settings.EMAIL_HOST_USER
    send_mail(subject, message, from_email, recipient_list)


@shared_task(bind=True)
def cancelar_pedidos_expirados(self):
    tempo_limite = timezone.now() - timedelta(minutes=1)
    pedidos_velhos = Pedido.objects.filter(
        Q(status=Pedido.StatusEnum.PENDENTE) & Q(data__lt=tempo_limite))
    for pedido in pedidos_velhos:
        pedido.status = Pedido.StatusEnum.RECUSADO
        pedido.save()
    
    