from django import forms
from django.contrib.auth.forms import (
    UserCreationForm,
    UserChangeForm,
)

from .models import Usuario


class UsuarioCreationForm(UserCreationForm):

    edad = forms.IntegerField(
        label="Edad",
        min_value=1,
        max_value=120,
        required=True
    )

    class Meta(UserCreationForm.Meta):
        model = Usuario
        fields = (
            "username",
            "email",
            "first_name",
            "last_name",
            "edad",
        )


class UsuarioChangeForm(UserChangeForm):

    class Meta:
        model = Usuario
        fields = "__all__"