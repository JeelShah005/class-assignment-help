from django.contrib.auth.models import AbstractUser
from django.db import models

class Customer(AbstractUser):
    email = models.EmailField(unique=True)
    contact_number = models.CharField(max_length=15, blank=True)