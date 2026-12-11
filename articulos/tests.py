from django.contrib.auth import get_user_model
from django.test import TestCase, override_settings
from django.urls import reverse

from .models import Articulo, Comentario


@override_settings(SECURE_SSL_REDIRECT=False)
class ArticuloTests(TestCase):

    @classmethod
    def setUpTestData(cls):

        cls.autor = get_user_model().objects.create_user(
            username="autor",
            email="autor@example.com",
            edad=21,
            password="TestPassword123!"
        )

        cls.lector = get_user_model().objects.create_user(
            username="lector",
            email="lector@example.com",
            edad=23,
            password="TestPassword123!"
        )

        cls.articulo = Articulo.objects.create(
            titulo="Artículo de prueba",
            categoria="tecnologia",
            contenido="Contenido de prueba del periódico.",
            autor=cls.autor
        )

        cls.articulo_ajeno = Articulo.objects.create(
            titulo="Publicación del lector",
            categoria="datos",
            contenido="Contenido de otro usuario.",
            autor=cls.lector
        )

    def test_modelo_articulo(self):

        self.assertEqual(
            str(self.articulo),
            "Artículo de prueba"
        )

    def test_lista_articulos(self):

        response = self.client.get(
            reverse("articulo_lista")
        )

        self.assertEqual(response.status_code, 200)

        self.assertContains(
            response,
            self.articulo.titulo
        )

    def test_detalle_articulo(self):

        response = self.client.get(
            self.articulo.get_absolute_url()
        )

        self.assertEqual(response.status_code, 200)

        self.assertContains(
            response,
            self.articulo.contenido
        )

    def test_crear_articulo(self):

        self.client.force_login(self.autor)

        response = self.client.post(
            reverse("articulo_crear"),
            {
                "titulo": "Nuevo artículo",
                "categoria": "software",
                "contenido": "Nuevo contenido.",
                "autor": self.lector.pk
            }
        )

        nuevo = Articulo.objects.get(
            titulo="Nuevo artículo"
        )

        self.assertEqual(nuevo.autor, self.autor)

        self.assertRedirects(
            response,
            nuevo.get_absolute_url()
        )

    def test_crear_sin_sesion(self):

        response = self.client.get(
            reverse("articulo_crear")
        )

        self.assertEqual(response.status_code, 302)

        self.assertIn(
            reverse("login"),
            response.url
        )

    def test_editar_articulo_propio(self):

        self.client.force_login(self.autor)

        response = self.client.post(
            reverse(
                "articulo_editar",
                args=[self.articulo.pk]
            ),
            {
                "titulo": "Título actualizado",
                "categoria": "tecnologia",
                "contenido": "Contenido actualizado."
            }
        )

        self.assertRedirects(
            response,
            self.articulo.get_absolute_url()
        )

        self.articulo.refresh_from_db()

        self.assertEqual(
            self.articulo.titulo,
            "Título actualizado"
        )

    def test_editar_articulo_ajeno(self):

        self.client.force_login(self.lector)

        response = self.client.get(
            reverse(
                "articulo_editar",
                args=[self.articulo.pk]
            )
        )

        self.assertEqual(response.status_code, 403)

    def test_eliminar_articulo_propio(self):

        self.client.force_login(self.autor)

        response = self.client.post(
            reverse(
                "articulo_eliminar",
                args=[self.articulo.pk]
            )
        )

        self.assertRedirects(
            response,
            reverse("articulo_lista")
        )

        self.assertFalse(
            Articulo.objects.filter(
                pk=self.articulo.pk
            ).exists()
        )

    def test_eliminar_articulo_ajeno(self):

        self.client.force_login(self.lector)

        response = self.client.post(
            reverse(
                "articulo_eliminar",
                args=[self.articulo.pk]
            )
        )

        self.assertEqual(response.status_code, 403)

        self.assertTrue(
            Articulo.objects.filter(
                pk=self.articulo.pk
            ).exists()
        )

    def test_eliminar_articulo_sin_sesion(self):

        response = self.client.post(
            reverse(
                "articulo_eliminar",
                args=[self.articulo.pk]
            )
        )

        self.assertEqual(response.status_code, 302)

        self.assertTrue(
            Articulo.objects.filter(
                pk=self.articulo.pk
            ).exists()
        )

    def test_get_eliminar_no_borra_articulo(self):

        self.client.force_login(self.autor)

        response = self.client.get(
            reverse(
                "articulo_eliminar",
                args=[self.articulo.pk]
            )
        )

        self.assertEqual(response.status_code, 200)

        self.assertTrue(
            Articulo.objects.filter(
                pk=self.articulo.pk
            ).exists()
        )

    def test_mis_articulos(self):

        self.client.force_login(self.autor)

        response = self.client.get(
            reverse("mis_articulos")
        )

        self.assertEqual(response.status_code, 200)

        self.assertContains(
            response,
            self.articulo.titulo
        )

        self.assertNotContains(
            response,
            self.articulo_ajeno.titulo
        )

    def test_mis_articulos_sin_sesion(self):

        response = self.client.get(
            reverse("mis_articulos")
        )

        self.assertEqual(response.status_code, 302)

    def test_botones_solo_para_autor(self):

        self.client.force_login(self.autor)

        response = self.client.get(
            self.articulo.get_absolute_url()
        )

        self.assertContains(response, "Editar artículo")
        self.assertContains(response, "Eliminar artículo")

        self.client.force_login(self.lector)

        response = self.client.get(
            self.articulo.get_absolute_url()
        )

        self.assertNotContains(response, "Editar artículo")
        self.assertNotContains(response, "Eliminar artículo")

    def test_pagina_403_personalizada(self):

        self.client.force_login(self.lector)

        response = self.client.get(
            reverse(
                "articulo_editar",
                args=[self.articulo.pk]
            )
        )

        self.assertEqual(response.status_code, 403)

        self.assertTemplateUsed(response, "403.html")

@override_settings(SECURE_SSL_REDIRECT=False)
class ComentarioTests(TestCase):

    @classmethod
    def setUpTestData(cls):

        cls.autor = get_user_model().objects.create_user(
            username="autor",
            email="autor@example.com",
            edad=21,
            password="TestPassword123!"
        )

        cls.lector = get_user_model().objects.create_user(
            username="lector",
            email="lector@example.com",
            edad=23,
            password="TestPassword123!"
        )

        cls.articulo = Articulo.objects.create(
            titulo="Artículo con comentarios",
            categoria="tecnologia",
            contenido="Contenido de prueba.",
            autor=cls.autor
        )

        cls.comentario = Comentario.objects.create(
            articulo=cls.articulo,
            autor=cls.lector,
            texto="Excelente artículo."
        )

    def test_modelo_comentario(self):

        self.assertEqual(
            str(self.comentario),
            "Excelente artículo."
        )

        self.assertEqual(
            self.comentario.articulo,
            self.articulo
        )

    def test_crear_comentario(self):

        self.client.force_login(self.autor)

        response = self.client.post(
            reverse(
                "comentario_crear",
                args=[self.articulo.pk]
            ),
            {
                "texto": "Gracias por compartir.",
                "autor": self.lector.pk
            }
        )

        self.assertEqual(response.status_code, 302)

        comentario = Comentario.objects.get(
            texto="Gracias por compartir."
        )

        self.assertEqual(comentario.autor, self.autor)

        self.assertEqual(
            comentario.articulo,
            self.articulo
        )

    def test_comentar_sin_sesion(self):

        response = self.client.post(
            reverse(
                "comentario_crear",
                args=[self.articulo.pk]
            ),
            {"texto": "Comentario sin sesión."}
        )

        self.assertEqual(response.status_code, 302)

        self.assertEqual(Comentario.objects.count(), 1)

    def test_comentarios_visibles_sin_sesion(self):

        response = self.client.get(
            self.articulo.get_absolute_url()
        )

        self.assertEqual(response.status_code, 200)

        self.assertContains(
            response,
            self.comentario.texto
        )

        self.assertNotContains(
            response,
            "Publicar comentario"
        )

    def test_contador_comentarios(self):

        Comentario.objects.create(
            articulo=self.articulo,
            autor=self.autor,
            texto="Segundo comentario."
        )

        self.assertEqual(
            self.articulo.comentarios.count(),
            2
        )

        response = self.client.get(
            reverse("articulo_lista")
        )

        self.assertContains(response, "2")

        self.assertContains(response, "comentarios")

    def test_eliminar_comentario_propio(self):

        self.client.force_login(self.lector)

        response = self.client.post(
            reverse(
                "comentario_eliminar",
                args=[self.comentario.pk]
            )
        )

        self.assertEqual(response.status_code, 302)

        self.assertFalse(
            Comentario.objects.filter(
                pk=self.comentario.pk
            ).exists()
        )

    def test_eliminar_comentario_ajeno(self):

        self.client.force_login(self.autor)

        response = self.client.post(
            reverse(
                "comentario_eliminar",
                args=[self.comentario.pk]
            )
        )

        self.assertEqual(response.status_code, 403)

        self.assertTrue(
            Comentario.objects.filter(
                pk=self.comentario.pk
            ).exists()
        )

    def test_get_no_elimina_comentario(self):

        self.client.force_login(self.lector)

        response = self.client.get(
            reverse(
                "comentario_eliminar",
                args=[self.comentario.pk]
            )
        )

        self.assertEqual(response.status_code, 405)

        self.assertTrue(
            Comentario.objects.filter(
                pk=self.comentario.pk
            ).exists()
        )

    def test_comentario_vacio(self):

        self.client.force_login(self.autor)

        response = self.client.post(
            reverse(
                "comentario_crear",
                args=[self.articulo.pk]
            ),
            {"texto": ""}
        )

        self.assertEqual(response.status_code, 400)

        self.assertTrue(
            response.context["comentario_form"].errors
        )

        self.assertEqual(Comentario.objects.count(), 1)