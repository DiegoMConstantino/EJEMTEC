from django.db import models

class Usuario(models.Model):
    id_usuario = models.AutoField(primary_key=True)
    nome = models.TextField(max_length=255)
    email = models.TextField(max_length=100 , unique=True , null=True , blank=True)
    senha = models.CharField(max_length=128)


class Produto(models.Model):
    id_produto = models.AutoField(primary_key=True)
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE)
    nome = models.TextField(max_length=255)
    quantidade = models.IntegerField()