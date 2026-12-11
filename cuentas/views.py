from django.contrib.auth import login
from django.views.generic import CreateView
from django.urls import reverse_lazy

from .forms import UsuarioCreationForm


class RegistroView(CreateView):
    form_class = UsuarioCreationForm
    template_name = "registration/registro.html"
    success_url = reverse_lazy("inicio")

    def form_valid(self, form):
        response = super().form_valid(form)
        login(self.request, self.object)
        return response