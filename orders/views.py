from django.shortcuts import render, redirect, get_object_or_404
from .models import Order, OrderItem
from core.models import MenuItem
from django.contrib.auth.decorators import login_required
from .forms import CheckoutForm  # you’d define this
from .models import Cart, CartItem

def _get_cart_order(request):
    # helper to get or create an "in-progress" order
    if not request.user.is_authenticated:
        return None
    order, created = Order.objects.get_or_create(user=request.user, status='PENDING')
    return order

@login_required
def cart_view(request):  # This replaces the earlier 'view_cart'
    cart, created = Cart.objects.get_or_create(user=request.user)
    cart_items = cart.items.select_related('menu_item')

    cart_data = []
    total = 0

    for item in cart_items:
        price = item.menu_item.price
        quantity = item.quantity
        subtotal = price * quantity
        total += subtotal
        cart_data.append({
            'id': item.id,
            'name': item.menu_item.name,
            'price': price,
            'quantity': quantity,
            'subtotal': subtotal,
        })

    return render(request, 'orders/cart.html', {
        'cart_items': cart_data,
        'total': total,
    })


@login_required
def remove_from_cart(request, item_id):
    cart = Cart.objects.filter(user=request.user).first()
    if not cart:
        return redirect('orders:cart')
    
    cart_item = CartItem.objects.filter(cart=cart, menu_item_id=item_id).first()
    if cart_item:
        cart_item.delete()

    return redirect('orders:cart')


@login_required
def checkout_view(request):
    order = _get_cart_order(request)
    if request.method == 'POST':
        form = CheckoutForm(request.POST)
        if form.is_valid():
            # Payment processing stub
            order.status = 'IN_PROGRESS'
            order.total = sum(item.price * item.quantity for item in order.items.all())
            order.save()
            return redirect('orders:order_confirmation')
    else:
        form = CheckoutForm()
    return render(request, 'orders/checkout.html', {'order': order, 'form': form})

@login_required
def order_confirmation(request):
    # show confirmation
    return render(request, 'orders/order_confirmation.html')

@login_required
def add_to_cart(request, item_id):
    menu_item = get_object_or_404(MenuItem, id=item_id)
    print("Adding Item: ", menu_item)

    # Get or create a cart for the current user
    cart, created = Cart.objects.get_or_create(user=request.user)

    # Check if the item is already in the cart
    cart_item, created = CartItem.objects.get_or_create(cart=cart, menu_item=menu_item)

    if not created:
        # If it exists, increment quantity
        cart_item.quantity += 1
        cart_item.save()

    return redirect('orders:cart')  # Redirect to cart page (you must define this URL name)

@login_required
def view_cart(request):
    cart, created = Cart.objects.get_or_create(user=request.user)
    cart_items = cart.items.select_related('menu_item')

    cart_data = []
    total = 0

    for item in cart_items:
        price = item.menu_item.price
        quantity = item.quantity
        subtotal = price * quantity
        total += subtotal
        cart_data.append({
            'name': item.menu_item.name,
            'price': price,
            'quantity': quantity,
            'subtotal': subtotal,
        })

    return render(request, 'orders/cart.html', {
        'cart_items': cart_data,
        'total': total,
    })


