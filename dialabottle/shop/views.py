# shop/views.py
import json
from django.shortcuts import render, redirect
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings

from .models import Order


# ----------------- Static Pages -----------------
def home(request):
    return render(request, "shop/home.html")


def about(request):
    return render(request, "shop/about-us.html")


def contact(request):
    return render(request, "shop/contact.html")


def products(request):
    return render(request, "shop/products.html")


# ----------------- Order Page -----------------
def order_view(request):
    # Predefined products + variants with sizes
    products = {
        "vodka": [
            {"name": "Absolut", "size": "750ml"},
            {"name": "Smirnoff", "size": "1L"},
            {"name": "Grey Goose", "size": "750ml"},
            {"name": "Belvedere", "size": "700ml"},
        ],
        "rum": [
            {"name": "Bacardi White", "size": "750ml"},
            {"name": "Bacardi Gold", "size": "1L"},
            {"name": "Captain Morgan Spiced", "size": "750ml"},
            {"name": "Malibu Coconut", "size": "750ml"},
        ],
        "whisky": [
            {"name": "Jameson Irish", "size": "750ml"},
            {"name": "Johnnie Walker Black Label", "size": "1L"},
            {"name": "Jack Daniels", "size": "750ml"},
            {"name": "Chivas Regal", "size": "1L"},
        ],
        "gin": [
            {"name": "Bombay Sapphire", "size": "750ml"},
            {"name": "Tanqueray", "size": "1L"},
            {"name": "Beefeater", "size": "700ml"},
            {"name": "Hendrick's", "size": "750ml"},
        ],
        "beer": [
            {"name": "Budweiser", "size": "6-pack (355ml)"},
            {"name": "Heineken", "size": "12-pack (330ml)"},
            {"name": "Coors Light", "size": "6-pack (355ml)"},
            {"name": "Corona", "size": "12-pack (355ml)"},
        ],
        "cider": [
            {"name": "Strongbow", "size": "500ml can"},
            {"name": "Somersby Apple", "size": "330ml bottle"},
            {"name": "Magners Pear", "size": "500ml bottle"},
        ],
        "wine": [
            {"name": "Moët & Chandon", "size": "750ml"},
            {"name": "Veuve Clicquot", "size": "750ml"},
            {"name": "Yellow Tail Shiraz", "size": "750ml"},
            {"name": "Barefoot Moscato", "size": "750ml"},
        ],
        "softdrinks": [
            {"name": "Coca Cola", "size": "2L"},
            {"name": "Sprite", "size": "1.5L"},
            {"name": "Red Bull", "size": "250ml can"},
            {"name": "Canada Dry Ginger Ale", "size": "355ml can"},
        ],
        "smokes": [
            {"name": "Marlboro Gold", "size": "20 pack"},
            {"name": "Marlboro Red", "size": "20 pack"},
            {"name": "Camel Blue", "size": "20 pack"},
            {"name": "Dunhill Switch", "size": "20 pack"},
        ],
    }

    # Support preselect via query param (e.g. /order/?product=vodka)
    preselected = request.GET.get("product", "").strip().lower()

    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        phone = request.POST.get("phone", "").strip()
        address = request.POST.get("address", "").strip()
        product = request.POST.get("product", "").strip()
        variant = request.POST.get("variant", "").strip()
        notes = request.POST.get("notes", "").strip()

        # Save order in DB
        order = Order.objects.create(
            name=name,
            phone=phone,
            address=address,
            product=product,
            variant=variant,
            notes=notes,
        )

        # Prepare email
        subject = f"New Order from {name or 'Guest'}"
        message = (
            f"New Order Received 🚀\n\n"
            f"Name: {name}\n"
            f"Phone: {phone}\n"
            f"Address: {address}\n"
            f"Product: {product}\n"
            f"Variant: {variant}\n"
            f"Notes: {notes}\n\n"
            "Thank you."
        )

        # Determine receiver email (fallback to DEFAULT_FROM_EMAIL)
        receiver = getattr(settings, "ORDER_RECEIVER_EMAIL", settings.DEFAULT_FROM_EMAIL)

        try:
            send_mail(
                subject,
                message,
                settings.DEFAULT_FROM_EMAIL,
                [receiver],
                fail_silently=False,
            )
        except Exception as e:
            # Email failed — order still saved. Inform the admin via message.
            messages.warning(
                request,
                "Order saved but email notification failed to send. Check mail settings."
            )
        else:
            messages.success(request, "Your order has been placed successfully!")

        # Redirect to order page (GET) to avoid duplicate POSTs
        return redirect("shop:order")

    # Render page with JSON product data and preselected product key
    return render(
        request,
        "shop/order.html",
        {
            "products": json.dumps(products),
            "preselected": preselected,
        },
    )
