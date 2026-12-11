from django.views.generic import TemplateView
from articulos.models import Articulo


class InicioView(TemplateView):

    template_name = "inicio.html"

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["articulos"] = Articulo.objects.all()[:6]

        return context