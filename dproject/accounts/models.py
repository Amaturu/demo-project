from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils.translation import gettext_lazy as _

class User(AbstractUser):
    username = models.CharField(
        max_length=150,
        unique=True,
        primary_key=True,
        verbose_name="пользователь",
    )
    
    class Meta:
        verbose_name = "пользователь"
        verbose_name_plural = "пользователи"