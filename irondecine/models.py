from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Countactus(models.Model):
    user_id=models.ForeignKey(User, on_delete=models.SET_NULL,null=True,)
    name=models.CharField(max_length=50)
    phoneno=models.IntegerField()
    email=models.EmailField(unique=True)
    massage=models.TextField(max_length=500)
    
    
    def __str__(self):
        return self.name
    
    