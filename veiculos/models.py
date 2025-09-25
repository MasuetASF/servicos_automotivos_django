from django.db import models

from clientes.models import Cliente


# Create your models here.
class Veiculo(models.Model):
    cliente = models.ForeignKey(
        Cliente,
        on_delete=models.CASCADE,
        related_name='veiculos',
    )
    marca = models.CharField(max_length=100)
    modelo = models.CharField(max_length=50)
    ano = models.IntegerField()
    placa = models.CharField(max_length=10, unique=True)

    def __str__(self):
        return f"{self.marca} - {self.modelo} - {self.placa}"
