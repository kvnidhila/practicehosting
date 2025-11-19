from django.db import models

# Create your models here.
from django.db import models
# Create your models here.
class Stb(models.Model):
    name=models.CharField(max_length=20)
    department=models.CharField(max_length=20)
    dep_id=models.IntegerField()

class Sbook(models.Model):
    name=models.CharField(max_length=20)
    department=models.CharField(max_length=20)
    photo=models.ImageField(upload_to='photos/')
    age=models.IntegerField()
