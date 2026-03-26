from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class UserDetail(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    middle_name = models.CharField(max_length=200, blank=True, null=True)
    address = models.TextField(blank=False, null=False)
    birthdate = models.DateField(blank=False, null=False)
    gender = models.CharField(max_length=1, blank=False, null=False)
    contactno = models.CharField(max_length=13, blank=False, null=False)

    def __str__(self):
        return f"{self.user.first_name} {self.user.last_name}"