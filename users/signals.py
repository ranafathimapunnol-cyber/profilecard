
from django.db.models.signals import post_save
from django.contrib.auth.models import User
# listener dispatch means it listens for signals and executes the function when the signal is received
from django.dispatch import receiver
# import the Profile model to create a profile when a new user is created
from .models import Profile



@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)
