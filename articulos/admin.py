from django.contrib import admin
from .models import Articulo


@admin.register(Articulo)
class ArticuloAdmin(admin.ModelAdmin):

    list_display = (
        "titulo",
        "categoria",
        "autor",
        "fecha",
    )

    list_filter = (
        "categoria",
        "fecha",
    )

    search_fields = (
        "titulo",
        "contenido",
        "autor__username",
    )

    ordering = ("-fecha",)