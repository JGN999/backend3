from django.db import models
from django.utils import timezone  # <-- asegúrate de tener este import

class Vehiculo(models.Model):
    TIPO_CHOICES = [
        ('CAMION', 'Camión'),
        ('FURGON', 'Furgón'),
        ('BUS', 'Bus'),
    ]
    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES)
    patente = models.CharField(max_length=10, unique=True)
    capacidad = models.IntegerField()

    def __str__(self):
        return self.patente


class Aeronave(models.Model):
    TIPO_CHOICES = [
        ('AVION', 'Avión'),
        ('HELICOPTERO', 'Helicóptero'),
    ]
    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES)
    matricula = models.CharField(max_length=10, unique=True)
    capacidad = models.IntegerField()

    def __str__(self):
        return self.matricula


class Conductor(models.Model):
    nombre = models.CharField(max_length=100)
    licencia = models.CharField(max_length=50)

    def __str__(self):
        return self.nombre


class Piloto(models.Model):
    nombre = models.CharField(max_length=100)
    licencia = models.CharField(max_length=50)

    def __str__(self):
        return self.nombre


class Ruta(models.Model):
    origen = models.CharField(max_length=100)
    destino = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.origen} -> {self.destino}"


class Cliente(models.Model):
    nombre = models.CharField(max_length=100)
    rut = models.CharField(max_length=12, unique=True)

    def __str__(self):
        return f"{self.nombre} ({self.rut})"


class Carga(models.Model):
    descripcion = models.CharField(max_length=200)
    tipo = models.CharField(max_length=50)
    peso = models.FloatField()
    volumen = models.FloatField()
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)

    def __str__(self):
        return self.descripcion


class Despacho(models.Model):
    ESTADO_CHOICES = [
        ('PENDIENTE', 'Pendiente'),
        ('EN RUTA', 'En ruta'),
        ('ENTREGADO', 'Entregado'),
    ]
    # Campo nueva/clave para filtrado por fecha:
    fecha = models.DateField(default=timezone.now)

    vehiculo = models.ForeignKey(Vehiculo, null=True, blank=True, on_delete=models.SET_NULL)
    aeronave = models.ForeignKey(Aeronave, null=True, blank=True, on_delete=models.SET_NULL)
    conductor = models.ForeignKey(Conductor, null=True, blank=True, on_delete=models.SET_NULL)
    piloto = models.ForeignKey(Piloto, null=True, blank=True, on_delete=models.SET_NULL)
    ruta = models.ForeignKey(Ruta, on_delete=models.CASCADE)
    carga = models.ForeignKey(Carga, on_delete=models.CASCADE)
    estado = models.CharField(max_length=20, choices=ESTADO_CHOICES)

    def __str__(self):
        return f"Despacho {self.id} - {self.estado}"
