# views.py
from django.shortcuts import render
from .forms import OrderCreateForm
from products.cart import Cart
from django.shortcuts import redirect, render
from .models import OrderItem
from .forms import OrderCreateForm
from products.cart import Cart
from .whatsapp import send_whatsapp_message


def checkout(request):
    """View to display the checkout form when user clicks 'Proceed to Checkout'."""
    cart = Cart(request)
    form = OrderCreateForm()
    return render(request, "orders/checkout.html", {"cart": cart, "form": form})


def place_order(request):
    """View to save the order and send WhatsApp after 'Place Order'."""
    cart = Cart(request)

    if request.method == "POST":
        form = OrderCreateForm(request.POST)
        if form.is_valid():
            order = form.save()
            for item in cart:
                OrderItem.objects.create(
                    order=order,
                    product=item["product"],
                    price=item["price"],
                    quantity=item["quantity"],
                )
            cart.clear()

            # Send WhatsApp message
            send_whatsapp_message(order)

            return render(request, "orders/order_created.html", {"order": order})
    else:
        # If accessed via GET, just redirect back to checkout
        return redirect("checkout")



