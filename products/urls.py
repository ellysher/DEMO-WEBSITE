from django.urls import path, include

from . import views
from . import views_cart

urlpatterns = [

          
    path('categories', views.product_categories, name='product_categories'),    
    path('category/<str:category_name>/', views.category_products, name='category_products'),
    path("product/<int:pk>/<slug:slug>/", views.product_detail, name="product_detail"),


    # CART URLS
    path('cart/', views_cart.cart_detail, name='cart_detail'),
    path('cart/add/<int:product_id>/', views_cart.cart_add, name='cart_add'),
    path('cart/remove/<int:product_id>/', views_cart.cart_remove, name='cart_remove'),

    # ADMIN URLs
    path('add_product', views.add_product, name='add_product'),
    path('update_product/<int:pk>/', views.update_product, name='update_product'),
    path('delete_product/<int:pk>/', views.delete_product, name='delete_product'),
]

