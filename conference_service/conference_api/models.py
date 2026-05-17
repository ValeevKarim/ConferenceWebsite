from django.db import models


class Conference(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.TextField(default='a', unique=True)
    date = models.TextField(default='a')
    place = models.TextField(default='a')
    deadline = models.TextField(default='a')
    def __str__(self):
        return self.name
# Create your models here.
