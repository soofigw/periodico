from django.contrib.auth.mixins import (
    LoginRequiredMixin,
    UserPassesTestMixin,
)

from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
)

from django.urls import reverse_lazy

from .models import Articulo


class ArticuloListaView(ListView):

    model = Articulo
    template_name = "articulos/lista.html"
    context_object_name = "articulos"


class ArticuloDetalleView(DetailView):

    model = Articulo
    template_name = "articulos/detalle.html"
    context_object_name = "articulo"


class ArticuloCrearView(LoginRequiredMixin, CreateView):

    model = Articulo
    template_name = "articulos/formulario.html"

    fields = [
        "titulo",
        "categoria",
        "contenido",
    ]

    def form_valid(self, form):

        form.instance.autor = self.request.user

        return super().form_valid(form)


class ArticuloEditarView(
    LoginRequiredMixin,
    UserPassesTestMixin,
    UpdateView
):

    model = Articulo
    template_name = "articulos/formulario.html"

    fields = [
        "titulo",
        "categoria",
        "contenido",
    ]

    def test_func(self):

        articulo = self.get_object()

        return articulo.autor == self.request.user


class ArticuloEliminarView(
    LoginRequiredMixin,
    UserPassesTestMixin,
    DeleteView
):

    model = Articulo
    template_name = "articulos/confirmar_eliminar.html"

    success_url = reverse_lazy("articulo_lista")
    http_method_names = ["get", "post", "head", "options"]

    def test_func(self):

        articulo = self.get_object()

        return articulo.autor == self.request.user


class MisArticulosView(LoginRequiredMixin, ListView):

    model = Articulo
    template_name = "articulos/mis_articulos.html"
    context_object_name = "articulos"

    def get_queryset(self):

        return Articulo.objects.filter(
            autor=self.request.user
        )