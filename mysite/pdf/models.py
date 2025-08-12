from django.db import models

# Create your models here.
class Profile(models.Model):
    name = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    phone = models.IntegerField()
    summary = models.TextField(max_length=1000, default="No summary stated.")
    work_experience = models.TextField(max_length=500)
    skills = models.CharField(max_length=1000)
    education = models.CharField(max_length=1000)

    def __str__(self):
        return self.name
