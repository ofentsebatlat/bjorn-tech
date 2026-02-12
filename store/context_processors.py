def cart(request):
    """
    Context processor to make the cart item count available in all templates.
    """
    if request.user.is_authenticated:
        from .models import Cart
        cart, created = Cart.objects.get_or_create(user=request.user)
        return {'cart_item_count': cart.items.count()}
    return {'cart_item_count': 0}
