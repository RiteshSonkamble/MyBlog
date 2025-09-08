from django.db import models
from django.contrib.auth.models import User


# Create your models here.

class Post(models.Model):
    title=models.CharField(max_length=255)
    content=models.TextField()
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)

    #one-to-many: One user can have many Posts
    author=models.ForeignKey(User, on_delete=models.CASCADE)

    # def __str__(self):
    #     return self.title
    
class Content(models.Model):    
    tit=models.CharField(max_length=20)
    cont=models.CharField(max_length=500)