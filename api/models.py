from django.db import models

 
class Niño(models.Model):
    CI = models.IntegerField(primary_key=True, db_column='ci')
    Nombre = models.CharField(max_length=100, db_column='nombre')
    Apellido = models.CharField(max_length=100, db_column='apellido')
    Fec_Nac = models.DateField(db_column='fec_nac')
    sexo = models.CharField(max_length=1, db_column='sexo')
    nacionalidad = models.CharField(max_length=100, db_column='nacionalidad')
    TutorCI = models.IntegerField(db_column='tutorci')
    TutorDosCI = models.IntegerField(db_column='tutordosci', null=True, blank=True)

    class Meta:
        db_table = 'niño'

class TutorPost(models.Model):
    CI = models.IntegerField(primary_key=True, db_column='CI')
    sexo = models.CharField(max_length=1, db_column='sexo')
    Nombre = models.CharField(max_length=100, db_column='Nombre')
    Apellido = models.CharField(max_length=100, db_column='Apellido')
    Email = models.CharField(max_length=100, db_column='email')
    Telefono = models.CharField(max_length=20, db_column='Telefono')
    localidad = models.CharField(max_length=100, db_column='Localidad')
    Calle = models.CharField(max_length=100, db_column='Calle')
    puerta = models.CharField(max_length=10, db_column='num_puer')
    Fec_Nac = models.DateField(db_column='fec_nac')

    class Meta:
        db_table = 'Tutor'




    
    



# Create your models here.

#post del formulario del ingreso del niño
#class IngresoninoPost(models.Model):
#    nombre = models.CharField(max_length=100)
#    apellido = models.CharField(max_length=100)
#    sexo = models.CharField(max_length=15)
#    fechanacimiendo = models.CharField(max_length=11)
#    CI = models.DecimalField(max_digits=20, decimal_places=0)
#    Nacionalidad = models.CharField(max_length=100)
#    TutorCI = models.DecimalField(max_digits=20, decimal_places=0)


#    def __str__(self):
#        return self.CI
    
    
    

    
