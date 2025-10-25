from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse

class AcademicResource(models.Model):
    RESOURCE_TYPE_CHOICES = [
        ('article', 'Article'),
        ('video', 'Video'),
        ('paper', 'Paper'),
    ]
    
    title = models.CharField(max_length=200)
    summary = models.TextField()
    source = models.CharField(max_length=100)
    link = models.URLField()
    resource_type = models.CharField(max_length=10, choices=RESOURCE_TYPE_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title

class Bookmark(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    resource = models.ForeignKey(AcademicResource, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ('user', 'resource')
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.user.username} - {self.resource.title}"
