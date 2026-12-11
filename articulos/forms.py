from django import forms
from .models import Comentario


class ComentarioForm(forms.ModelForm):

    class Meta:

        model = Comentario

        fields = ["texto"]

        widgets = {
            "texto": forms.Textarea(
                attrs={
                    "rows": 3,
                    "placeholder": "Comparte tu opinión..."
                }
            )
        }

        labels = {
            "texto": "Tu comentario"
        }