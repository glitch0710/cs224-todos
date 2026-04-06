from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Todo(models.Model):
    todo = models.CharField(max_length=150, blank=False, null=False)
    description = models.TextField(blank=True, null=True, default='No description')
    status = models.BooleanField(default=False)
    is_deleted = models.BooleanField(default=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, blank=False, null=False)
    date_created = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.todo