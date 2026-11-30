from django.db import models
from users.models import User
# Create your models here.
class Message(models.Model):
    author=models.ForeignKey(User,on_delete=models.CASCADE)
    text=models.CharField(max_length=255)
    sent_on=models.DateTimeField(auto_now=True)