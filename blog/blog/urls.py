from django.urls import path

from .views import (
    ProductoListView,
    ProductoDetailView,
    ProductoCreateView,
    ProductoUpdateView,
    ProductoDeleteView,
    cerrar_sesion,
)



urlpatterns = [

    path(
        "",
        ProductoListView.as_view(),
        name="lista_productos"
    ),


    path(
        "producto/<int:pk>/",
        ProductoDetailView.as_view(),
        name="detalle_producto"
    ),


path(
    "crear/",
    ProductoCreateView.as_view(),
    name="crear_producto"
),


    path(
        "editar/<int:pk>/",
        ProductoUpdateView.as_view(),
        name="editar_producto"
    ),


    path(
        "eliminar/<int:pk>/",
        ProductoDeleteView.as_view(),
        name="eliminar_producto"
    ),


    path(
        "cerrar-sesion/",
        cerrar_sesion,
        name="cerrar_sesion"
    ),

]