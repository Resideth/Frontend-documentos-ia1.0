from django.contrib.auth.models import User
from django.db import models
from django.db import models
from django.contrib.auth.models import User

class PerfilUsuario(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="perfil")
    rol = models.CharField(max_length=20, choices=[("admin", "Admin"), ("aprendiz", "Aprendiz")])

    def __str__(self):
        return f"{self.user.username} - {self.rol}"

class PerfilUsuario(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="perfil")
    rol = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.user.username} - {self.rol}"


class Documento(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    tipo_documento = models.CharField(max_length=50)
    archivo = models.FileField(upload_to="documentos/")
    fecha_subida = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.usuario.username} - {self.tipo_documento}"