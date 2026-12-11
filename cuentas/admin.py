from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import Usuario
from .forms import (
    UsuarioCreationForm,
    UsuarioChangeForm,
)


@admin.register(Usuario)
class UsuarioAdmin(UserAdmin):

    add_form = UsuarioCreationForm
    form = UsuarioChangeForm
    model = Usuario

    list_display = (
        "username",
        "email",
        "first_name",
        "last_name",
        "edad",
        "is_staff",
    )

    fieldsets = UserAdmin.fieldsets + (
        (
            "Información adicional",
            {
                "fields": ("edad",)
            }
        ),
    )

    add_fieldsets = UserAdmin.add_fieldsets + (
        (
            "Información personal",
            {
                "fields": (
                    "email",
                    "first_name",
                    "last_name",
                    "edad",
                )
            }
        ),
    )


admin.site.site_header = "Administración del periódico"
admin.site.site_title = "The Digital Journal"
admin.site.index_title = "Gestión del periódico"