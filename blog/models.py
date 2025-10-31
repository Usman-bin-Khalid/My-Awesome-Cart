from datetime import date
from django.db import models

# Create your models here.
class Blog(models.Model):
  blogId = models.AutoField
  blogName = models.CharField(max_length=30, default="Untitled Blog")
  blogDate = models.DateField(default=date.today)
  blogDescription = models.CharField(max_length=300 , default="Untitled Description")