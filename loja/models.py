from django.db import models
from produtos.models import Produto
from core.models import CustomUser

# Create your models here.
class Pedido(models.Model):
    class StatusEnum(models.TextChoices):
        PENDENTE = 'PENDENTE', 'Pendente'
        APROVADO = 'APROVADO', 'Aprovado'
        RECUSADO = 'RECUSADO', 'Recusado'
    data = models.DateTimeField(auto_now_add=True)
    usuario = models.ForeignKey(
        CustomUser,
        on_delete=models.DO_NOTHING)
    produtos = models.ManyToManyField(Produto)
    valor_total = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(
        max_length=25,
        choices=StatusEnum.choices,
        default=StatusEnum.PENDENTE)

    def __str__(self):
        return str(self.id)

