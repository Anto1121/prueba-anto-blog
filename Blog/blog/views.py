from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Articulo
from .forms import ArticuloForm


# ── LIST: Ver todos los artículos ────────────────────────────────────────────
def lista_articulos(request):
    """Página pública: muestra artículos publicados. 
       Si el usuario está autenticado, también ve los suyos sin publicar."""
    if request.user.is_authenticated:
        articulos = Articulo.objects.filter(autor=request.user)
    else:
        articulos = Articulo.objects.filter(publicado=True)
    return render(request, 'blog/lista.html', {'articulos': articulos})

# ── DETAIL: Ver un artículo ────────────────────────────────────────────────
def detalle_articulo(request, pk):
    articulo = get_object_or_404(Articulo, pk=pk)
    # Solo el autor puede ver sus artículos no publicados
    if not articulo.publicado and articulo.autor != request.user:
        messages.error(request, 'Este artículo no está disponible.')
        return redirect('lista_articulos')
    return render(request, 'blog/detalle.html', {'articulo': articulo})

# ── CREATE: Crear artículo ────────────────────────────────────────────────
@login_required  # solo usuarios autenticados pueden crear
def crear_articulo(request):
    if request.method == 'POST':
        form = ArticuloForm(request.POST)
        if form.is_valid():
            articulo = form.save(commit=False)  # no guarda aún en BD
            articulo.autor = request.user       # asigna el usuario actual
            articulo.save()
            messages.success(request, '¡Artículo creado exitosamente!')
            return redirect('detalle_articulo', pk=articulo.pk)
    else:
        form = ArticuloForm()
    return render(request, 'blog/form.html', {'form': form, 'accion': 'Crear'})
# ── UPDATE: Editar artículo ────────────────────────────────────────────────
@login_required
def editar_articulo(request, pk):
    articulo = get_object_or_404(Articulo, pk=pk, autor=request.user)  # solo el autor puede editar
    if request.method == 'POST':
        form = ArticuloForm(request.POST, instance=articulo)
        if form.is_valid():
            form.save()
            messages.success(request, '¡Artículo actualizado!')
            return redirect('detalle_articulo', pk=articulo.pk)
    else:
        form = ArticuloForm(instance=articulo)
    return render(request, 'blog/form.html', {'form': form, 'accion': 'Editar', 'articulo': articulo})

# ── DELETE: Eliminar artículo ──────────────────────────────────────────────
@login_required
def eliminar_articulo(request, pk):
    articulo = get_object_or_404(Articulo, pk=pk, autor=request.user)
    if request.method == 'POST':
        articulo.delete()
        messages.success(request, 'Artículo eliminado.')
        return redirect('lista_articulos')
    return render(request, 'blog/confirmar_eliminar.html', {'articulo': articulo})

