from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError
from django.db import models

def validate_institutional_email(value):
    if not value.endswith('@escuelasproa.edu.ar'):
        raise ValidationError(
            'Solo se permiten correos institucionales (@escuelasproa.edu.ar)'
        )

class User(AbstractUser):
    email = models.EmailField(
        unique=True,
        validators=[validate_institutional_email],
        verbose_name='Correo electrónico'
    )
    
    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = ['email']
    
    def __str__(self):
        return self.username