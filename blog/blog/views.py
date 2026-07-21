from django.urls import reverse_lazy

from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
)

from django.contrib.auth.views import LoginView
from django.contrib.auth import logout
from django.shortcuts import redirect

from .models import Producto


class MiLoginView(LoginView):
    template_name = "registration/login.html"

    def get_success_url(self):
        return reverse_lazy("lista_productos")


class ProductoListView(ListView):
    model = Producto
    template_name = "blog/lista_productos.html"
    context_object_name = "productos"

    def get_queryset(self):
        productos = Producto.objects.all()

        buscar = self.request.GET.get("buscar")

        if buscar:
            productos = productos.filter(nombre__icontains=buscar)

        return productos


class ProductoDetailView(DetailView):
    model = Producto
    template_name = "blog/detalle_producto.html"


class ProductoCreateView(CreateView):
    model = Producto
    fields = [
        "nombre",
        "descripcion",
        "precio"
    ]

    template_name = "blog/form_producto.html"
    success_url = reverse_lazy("lista_productos")

    def form_valid(self, form):
        form.instance.usuario = self.request.user
        return super().form_valid(form)


class ProductoUpdateView(UpdateView):
    model = Producto

    fields = [
        "nombre",
        "descripcion",
        "precio"
    ]

    template_name = "blog/form_producto.html"
    success_url = reverse_lazy("lista_productos")


class ProductoDeleteView(DeleteView):
    model = Producto
    template_name = "blog/confirmar_eliminar_producto.html"
    success_url = reverse_lazy("lista_productos")


def cerrar_sesion(request):
    logout(request)
    return redirect("lista_productos")