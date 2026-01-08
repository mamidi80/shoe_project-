from django.db import models

# Create your models here.
class Shoedetail(models.Model):
    Id = models.AutoField(primary_key=True)
    Size = models.IntegerField(default=7)
    Color = models.CharField(max_length=10,default='red')
    Price = models.IntegerField(default=2)
    Availability = models.CharField(max_length=9,default='available')

