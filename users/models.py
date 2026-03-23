from django.contrib.auth.models import AbstractUser
from django.db import models


class AbstractCustomUser(AbstractUser):
    """
    Abstract custom user model that extends Django's AbstractUser.
    This model provides additional fields and functionality for user management.
    """
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=20, blank=True, null=True)
    date_of_birth = models.DateField(blank=True, null=True)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']
    
    class Meta:
        abstract = True
        verbose_name = 'User'
        verbose_name_plural = 'Users'
    
    def __str__(self):
        return self.email


class User(AbstractCustomUser):
    """
    Concrete user model that inherits from AbstractCustomUser.
    This is the model that will be used throughout the application.
    """
    
    class Meta(AbstractCustomUser.Meta):
        abstract = False
