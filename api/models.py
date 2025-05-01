from django.db import models

# Create your models here.

#post del formulario del ingreso del niño
class IngresoninoPost(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    sexo = models.CharField(max_length=15)
    fechanacimiendo = models.CharField(max_length=11)
    CI = models.DecimalField(max_digits=20, decimal_places=0)
    Nacionalidad = models.CharField(max_length=100)
    TutorCI = models.DecimalField(max_digits=20, decimal_places=0)


    def __str__(self):
        return self.CI
    
    
    

    
