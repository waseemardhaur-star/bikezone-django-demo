"""
TOPIC: signals -- a publish/subscribe pattern baked into Django. Whenever
ANY code calls User.save() (signup, admin, shell, tests...), Django fires
post_save, and this function runs automatically to create a matching
Profile. Decoupled: the signup view never needs to know Profile exists.
"""
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import Profile


@receiver(post_save, sender=User)
def create_profile_for_new_user(sender, instance, created, **kwargs):
    # `created` is True only the first time this User row is inserted.
    if created:
        Profile.objects.create(user=instance)
