from django.conf import settings
from django.db import models
from django.urls import reverse


class Articulo(models.Model):

    CATEGORIAS = [
        ("tecnologia", "Tecnología"),
        ("software", "Software"),
        ("datos", "Ingeniería de datos"),
        ("ciencia", "Ciencia"),
        ("innovacion", "Innovación"),
    ]

    titulo = models.CharField(
        max_length=200,
        verbose_name="Título"
    )

    categoria = models.CharField(
        max_length=20,
        choices=CATEGORIAS,
        default="tecnologia",
        verbose_name="Categoría"
    )

    contenido = models.TextField(
        verbose_name="Contenido"
    )

    fecha = models.DateTimeField(
        auto_now_add=True
    )

    autor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="articulos"
    )

    class Meta:
        ordering = ["-fecha"]
        verbose_name = "Artículo"
        verbose_name_plural = "Artículos"

    def __str__(self):
        return self.titulo

    def get_absolute_url(self):
        return reverse(
            "articulo_detalle",
            kwargs={"pk": self.pk}
        )

class Comentario(models.Model):

    articulo = models.ForeignKey(
        Articulo,
        on_delete=models.CASCADE,
        related_name="comentarios"
    )

    autor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="comentarios"
    )

    texto = models.TextField(
        verbose_name="Comentario"
    )

    fecha = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        ordering = ["fecha"]
        verbose_name = "Comentario"
        verbose_name_plural = "Comentarios"

    def __str__(self):
        return self.texto[:50]