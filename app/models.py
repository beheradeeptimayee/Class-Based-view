from django.db import models

# Create your models here.

class School(models.Model):
    Sc_name=models.CharField()
    Sc_address=models.CharField()
    Sc_principal=models.CharField()
    