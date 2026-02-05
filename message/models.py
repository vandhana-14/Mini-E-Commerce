from django.db import models

# Create your models here.
class accessories_details(models.Model):
    name=models.CharField(max_length=30)
    price=models.IntegerField()
    desc=models.CharField()
    offer=models.BooleanField()
    image=models.ImageField(upload_to='pics/')