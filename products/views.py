from django.shortcuts import render,redirect, get_object_or_404
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from django.http import HttpResponse
from sympy import Min
from . forms import ProductForm
from .models import Product

# Create your views here.




from django.db.models import Min, F

def product_categories(request):
    category_prices = (
        Product.objects
        .values('category')
        .annotate(lowest_price=Min(F('price')))
    )

    category_price_dict = {
        item['category']: item['lowest_price'] for item in category_prices
    }

    return render(request, 'products/categories2.html', {
        'category_price_dict': category_price_dict
    })
    







# def product_list(request):
#     products = Product.objects.all()
#     return render(request, 'products/products.html', {'products': products})

def category_products(request, category_name):
    products = Product.objects.filter(category=category_name)

    # Map category code to display label
    category_label = dict(Product.CATEGORY_CHOICES).get(category_name, category_name)

    context = {
        'products': products,
        'category': category_label,
    }
    return render(request, 'products/category_products.html', context)


def product_detail(request, pk, slug):
    product = get_object_or_404(Product, pk=pk, slug=slug)

    related_products = Product.objects.filter(
        category=product.category
    ).exclude(pk=product.pk)[:4]

    return render(request, "products/product_detail.html", {
        "product": product,
        "related_products": related_products
    })





### ADMIN VIEWS ###

@staff_member_required
def add_product(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('category_products', category_name=form.cleaned_data['category'])  
    else:
        form = ProductForm()
    
    return render(request, 'products/add_product.html', {'form': form})

@staff_member_required
def update_product(request, pk):
    # Get product or show 404 if not found
    product = get_object_or_404(Product, pk=pk)

    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            return redirect('category_products', category_name=product.category)
    else:
        # Pre-fill form with product data
        form = ProductForm(instance=product)

    return render(request, 'products/add_product.html', {'form': form})



@staff_member_required
def delete_product(request, pk):
    product = get_object_or_404(Product, pk=pk)
    category_name = product.category  # adjust based on your URL pattern
    product.delete()
    return redirect('category_products', category_name=category_name)



