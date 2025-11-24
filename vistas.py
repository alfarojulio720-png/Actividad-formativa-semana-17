from django.shortcuts import render, redirect
from .models import Categoria, Producto
from .forms import CategoriaForm, ProductoForm

# Vista para mostrar todas las categorías
def lista_categorias(request):
    categorias = Categoria.objects.all()
    return render(request, 'app/lista_categorias.html', {'categorias': categorias})

# Vista para agregar una nueva categoría
def agregar_categoria(request):
    if request.method == 'POST':
        form = CategoriaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_categorias')
    else:
        form = CategoriaForm()
    return render(request, 'app/agregar_categoria.html', {'form': form})

# Vista para mostrar todos los productos
def lista_productos(request):
    productos = Producto.objects.all()
    return render(request, 'app/lista_productos.html', {'productos': productos})

# Vista para agregar un nuevo producto
def agregar_producto(request):
    if request.method == 'POST':
        form = ProductoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_productos')
    else:
        form = ProductoForm()
    return render(request, 'app/agregar_producto.html', {'form': form})
