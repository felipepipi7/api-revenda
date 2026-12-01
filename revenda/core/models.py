from django.db import models


class Carro(models.Model):
    modelo = models.CharField(max_length=200)
    marca = models.CharField(max_length=150)
    ano = models.IntegerField()
    categoria = models.CharField(max_length=100)
    valor = models.DecimalField(max_digits=10, decimal_places=2)
    url_imagem = models.URLField(max_length=500, blank=True, null=True)

    def __str__(self):
        return f"{self.marca} {self.modelo} ({self.ano})"