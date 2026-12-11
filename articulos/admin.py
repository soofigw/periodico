from django.contrib import admin

from .models import Articulo, Comentario


class ComentarioInline(admin.TabularInline):

    model = Comentario
    extra = 0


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

    inlines = [ComentarioInline]


@admin.register(Comentario)
class ComentarioAdmin(admin.ModelAdmin):

    list_display = (
        "articulo",
        "autor",
        "texto",
        "fecha",
    )

    list_filter = ("fecha",)

    search_fields = (
        "texto",
        "autor__username",
        "articulo__titulo",
    )