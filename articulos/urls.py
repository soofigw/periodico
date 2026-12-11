from django.urls import path


from .views import (
    ArticuloListaView,
    ArticuloDetalleView,
    ArticuloCrearView,
    ArticuloEditarView,
    ArticuloEliminarView,
    MisArticulosView,
    ComentarioCrearView,
    ComentarioEliminarView,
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
    path(
    "<int:pk>/comentar/",
    ComentarioCrearView.as_view(),
    name="comentario_crear"
    ),

    path(
        "comentarios/<int:pk>/eliminar/",
        ComentarioEliminarView.as_view(),
        name="comentario_eliminar"
    ),

]