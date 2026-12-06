from django.db import models
from django.contrib.auth.models import User

class Task(models.Model):
    PRIORITY_CHOICES = [
        ('Low', 'Low'),
        ('Medium', 'Medium'),
        ('High', 'High'),
    ]

    user = models.ForeignKey(User, on_delete = models.CASCADE, related_name = 'tasks')
    title = models.CharField(max_length = 200)
    description =models.TextField(blank = True)
    priority = models.CharField(max_length = 10, choices = PRIORITY_CHOICES, default = 'Medium')
    due_date = models.DateField(null = True, blank = True)
    is_completed = models.BooleanField(default = True)
    created_at = models.DateTimeField(auto_now_add = True)

    class Meta:
        ordering = ['is_completed', 'due_date', '-created_at']

    def __str__(self):
        return f"{self.title} ({self.user.username})"
    

