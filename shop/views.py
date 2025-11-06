from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator
from .models import Product, Category, Cart, CartItem
from django.conf import settings




# --- Page d'accueil avec recherche et pagination ---
def index(request):
    categories = Category.objects.all()
    query = request.GET.get('item_name')
    
    if query:
        product_list = Product.objects.filter(title__icontains=query)
    else:
        product_list = Product.objects.all()

    paginator = Paginator(product_list, 8)
    page = request.GET.get('page')
    product_object = paginator.get_page(page)

    return render(request, 'shop/index.html', {
        'product_object': product_object,
        'categories': categories,
    })


def produit_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    categories = Category.objects.all()
    return render(request, 'shop/produit_detail.html', {
        'product': product,
        'categories': categories
    })


def category_detail(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    products = Product.objects.filter(category=category)
    categories = Category.objects.all()
    return render(request, 'shop/category_detail.html', {
        'category': category,
        'products': products,
        'categories': categories
    })


# --- Panier et paiement PayPal ---
def panier(request):
    if request.user.is_authenticated:
        cart, created = Cart.objects.get_or_create(user=request.user)
    else:
        cart_id = request.session.get('cart_id')
        if cart_id:
            cart = Cart.objects.get(id=cart_id)
        else:
            cart = None

    total = cart.total_price() if cart else 0

    if request.method == "POST" and cart and total > 0:
        payment = paypalrestsdk.Payment({
            "intent": "sale",
            "payer": {"payment_method": "paypal"},
            "redirect_urls": {
                "return_url": request.build_absolute_uri('/paiement-success/'),
                "cancel_url": request.build_absolute_uri('/panier/')
            },
            "transactions": [{
                "item_list": {
                    "items": [{
                        "name": f"Commande de {request.user.username if request.user.is_authenticated else 'Invité'}",
                        "sku": f"cart-{cart.id}",
                        "price": str(total),
                        "currency": "MAD",
                        "quantity": 1
                    }]
                },
                "amount": {"total": str(total), "currency": "MAD"},
                "description": "Paiement de la commande sur Chakir-Shop"
            }]
        })

        if payment.create():
            for link in payment.links:
                if link.method == "REDIRECT":
                    return redirect(link.href)
        else:
            return render(request, 'shop/panier.html', {'cart': cart, 'error': payment.error})

    return render(request, 'shop/panier.html', {'cart': cart})


def paiement_success(request):
    return render(request, 'shop/paiement_success.html')


# --- Ajouter au panier ---
def ajouter_au_panier(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    if request.user.is_authenticated:
        cart, created = Cart.objects.get_or_create(user=request.user)
    else:
        cart_id = request.session.get('cart_id')
        if cart_id:
            cart = Cart.objects.get(id=cart_id)
        else:
            cart = Cart.objects.create()
            request.session['cart_id'] = cart.id

    cart_item, created = CartItem.objects.get_or_create(cart=cart, product=product)
    if not created:
        cart_item.quantity += 1
        cart_item.save()

    return redirect(request.META.get('HTTP_REFERER', 'index'))


def retirer_du_panier(request, item_id):
    item = get_object_or_404(CartItem, id=item_id)
    item.delete()
    return redirect('panier')
