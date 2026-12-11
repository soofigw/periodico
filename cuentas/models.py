from django.contrib.auth.models import AbstractUser
from django.core.validators import (
    MinValueValidator,
    MaxValueValidator,
)
from django.db import models


class Usuario(AbstractUser):

    email = models.EmailField(
        "Correo electrónico",
        unique=True
    )

    edad = models.PositiveSmallIntegerField(
        "Edad",
        null=True,
        blank=True,
        validators=[
            MinValueValidator(1),
            MaxValueValidator(120)
        ]
    )

    REQUIRED_FIELDS = ["email"]

    class Meta:
        verbose_name = "Usuario"
        verbose_name_plural = "Usuarios"

    def __str__(self):
        return self.username