from django.shortcuts import get_object_or_404
from django.http import HttpResponseRedirect

from .models import Articulo, Comentario
from .forms import ComentarioForm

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

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["comentarios"] = (
            self.object.comentarios.select_related("autor")
        )

        context["comentario_form"] = kwargs.get(
         "comentario_form",
            ComentarioForm()
        )

        return context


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

class ComentarioCrearView(LoginRequiredMixin, CreateView):

    model = Comentario
    form_class = ComentarioForm
    http_method_names = ["post"]

    def form_valid(self, form):

        articulo = get_object_or_404(
            Articulo,
            pk=self.kwargs["pk"]
        )

        form.instance.articulo = articulo
        form.instance.autor = self.request.user

        return super().form_valid(form)

    def form_invalid(self, form):

        from django.shortcuts import render

        articulo = get_object_or_404(
            Articulo,
            pk=self.kwargs["pk"]
        )

        return render(
            self.request,
            "articulos/detalle.html",
            {
                "articulo": articulo,
                "comentarios": articulo.comentarios.select_related(
                    "autor"
                ),
                "comentario_form": form,
            },
            status=400
        )

    def get_success_url(self):

        return (
            self.object.articulo.get_absolute_url()
            + "#comentarios"
        )

class ComentarioEliminarView(
    LoginRequiredMixin,
    UserPassesTestMixin,
    DeleteView
):

    model = Comentario

    http_method_names = ["post"]

    def test_func(self):

        comentario = self.get_object()

        return comentario.autor == self.request.user

    def get_success_url(self):

        return (
            self.object.articulo.get_absolute_url()
            + "#comentarios"
        )