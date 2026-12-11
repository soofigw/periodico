from django.urls import path

from .views import (
    ArticuloListaView,
    ArticuloDetalleView,
    ArticuloCrearView,
    ArticuloEditarView,
    ArticuloEliminarView,
    MisArticulosView,
)


urlpatterns = [

    path(
        "",
        ArticuloListaView.as_view(),
        name="articulo_lista"
    ),

    path(
        "nuevo/",
        ArticuloCrearView.as_view(),
        name="articulo_crear"
    ),

    path(
        "mis-articulos/",
        MisArticulosView.as_view(),
        name="mis_articulos"
    ),

    path(
        "<int:pk>/",
        ArticuloDetalleView.as_view(),
        name="articulo_detalle"
    ),

    path(
        "<int:pk>/editar/",
        ArticuloEditarView.as_view(),
        name="articulo_editar"
    ),

    path(
        "<int:pk>/eliminar/",
        ArticuloEliminarView.as_view(),
        name="articulo_eliminar"
    ),

]