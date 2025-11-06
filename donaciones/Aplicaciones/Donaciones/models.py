from django.db import models

# Modelo para Donante
class Donante(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    correo_electronico = models.EmailField(unique=True)
    telefono = models.CharField(max_length=15, blank=True, null=True)
    direccion = models.CharField(max_length=255, blank=True, null=True)
    fecha_registro = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nombre} {self.apellido}"

# Modelo para Causa o Proyecto
class Causa(models.Model):
    titulo = models.CharField(max_length=150)
    descripcion = models.TextField()
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_cierre = models.DateTimeField(blank=True, null=True)
    meta_recaudacion = models.DecimalField(max_digits=12, decimal_places=2)

    def __str__(self):
        return self.titulo

# Modelo para Donaciones
class Donacion(models.Model):
    donante = models.ForeignKey(Donante, on_delete=models.CASCADE, related_name='donaciones')
    causa = models.ForeignKey(Causa, on_delete=models.CASCADE, related_name='donaciones', null=True, blank=True)
    monto = models.DecimalField(max_digits=12, decimal_places=2)
    fecha_donacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Donación de {self.donante} - ${self.monto} a {self.causa}"
