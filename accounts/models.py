from django.db import models
from django.contrib.auth.models import User


class Profile(models.Model):
    """Extended user profile with additional information."""
    
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    bio = models.TextField(max_length=500, blank=True)
    location = models.CharField(max_length=100, blank=True)
    website = models.URLField(max_length=200, blank=True)
    avatar = models.ImageField(upload_to='avatars/', default='avatars/default.png', blank=True)
    reputation = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.user.username}'s profile"
    
    def update_reputation(self, points):
        """Update user reputation by given points."""
        self.reputation += points
        self.save()
    
    @property
    def question_count(self):
        return self.user.questions.count()
    
    @property
    def answer_count(self):
        return self.user.answers.count()

