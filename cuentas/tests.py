import re

from django.contrib.auth import get_user_model
from django.core import mail
from django.test import TestCase, override_settings
from django.urls import reverse


@override_settings(
    EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend",
    DEFAULT_FROM_EMAIL="no-reply@example.com",
    SECURE_SSL_REDIRECT=False,
)
class RecuperacionPasswordTests(TestCase):

    @classmethod
    def setUpTestData(cls):

        cls.usuario = get_user_model().objects.create_user(
            username="lectora",
            email="lectora@example.com",
            edad=21,
            password="TestPassword123!"
        )

    def test_pagina_recuperacion(self):

        response = self.client.get(
            reverse("password_reset")
        )

        self.assertEqual(response.status_code, 200)

        self.assertContains(
            response,
            "Recuperar contraseña"
        )

    def test_envio_correo_recuperacion(self):

        response = self.client.post(
            reverse("password_reset"),
            {"email": self.usuario.email}
        )

        self.assertRedirects(
            response,
            reverse("password_reset_done")
        )

        self.assertEqual(len(mail.outbox), 1)

        self.assertEqual(
            mail.outbox[0].to,
            [self.usuario.email]
        )

    def test_correo_no_registrado(self):

        response = self.client.post(
            reverse("password_reset"),
            {"email": "inexistente@example.com"}
        )

        self.assertRedirects(
            response,
            reverse("password_reset_done")
        )

        self.assertEqual(len(mail.outbox), 0)

    def test_abrir_enlace_del_correo(self):

        self.client.post(
            reverse("password_reset"),
            {"email": self.usuario.email}
        )

        enlace = re.search(
            r"https?://[^\s]+",
            mail.outbox[0].body
        ).group(0)

        response = self.client.get(
            enlace,
            follow=True
        )

        self.assertEqual(response.status_code, 200)

        self.assertTrue(response.context["validlink"])

        self.assertContains(
            response,
            "Establecer nueva contraseña"
        )

    def test_restablecer_password(self):

        self.client.post(
            reverse("password_reset"),
            {"email": self.usuario.email}
        )

        enlace = re.search(
            r"https?://[^\s]+",
            mail.outbox[0].body
        ).group(0)

        response = self.client.get(
            enlace,
            follow=True
        )

        url_confirmacion = response.request["PATH_INFO"]

        response = self.client.post(
            url_confirmacion,
            {
                "new_password1": "NuevaPassword789!",
                "new_password2": "NuevaPassword789!"
            }
        )

        self.assertRedirects(
            response,
            reverse("password_reset_complete")
        )

        self.usuario.refresh_from_db()

        self.assertTrue(
            self.usuario.check_password(
                "NuevaPassword789!"
            )
        )

        self.assertTrue(
            self.client.login(
                username="lectora",
                password="NuevaPassword789!"
            )
        )