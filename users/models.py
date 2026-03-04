from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save  # runs after a model is saved
from django.dispatch import receiver  # listener


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    avatar = models.ImageField(upload_to='avatars/', null=True, blank=True)
    bio = models.TextField(blank=True)
    phone_number = models.CharField(max_length=15, blank=True)

    def __str__(self):
        return self.user.username
