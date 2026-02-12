from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth import login
from django.contrib import messages
from django.db.models import Q
from django.core.paginator import Paginator
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth import update_session_auth_hash
from django.db import transaction
from django.utils import timezone
from .models import Product, Cart, CartItem, Order, OrderItem, Review
from .forms import CustomUserCreationForm, ProductForm, ReviewForm

def is_admin(user):
    return user.is_authenticated and (user.is_superuser or user.is_staff)
from django.contrib.auth.decorators import login_required

@login_required
def home(request):
  
    latest_products = Product.objects.all()[:6]
    context = {
        'latest_products': latest_products,
        'title': 'Home - Bjorn-Tech'
    }
    return render(request, 'store/home.html', context)

def product_list(request):
   
    products = Product.objects.all()
    
    search_query = request.GET.get('search', '')
    if search_query:
        products = products.filter(
            Q(name__icontains=search_query) | 
            Q(description__icontains=search_query)
        )
    
   
    paginator = Paginator(products, 12)  
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'search_query': search_query,
    }
    return render(request, 'store/product_list.html', context)


def product_detail(request, pk):
    
    product = get_object_or_404(Product, pk=pk)
    context = {
        'product': product,
    }
    return render(request, 'store/product_detail.html', context)


@login_required
@user_passes_test(is_admin, login_url='store:home')
def product_create(request):
    
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save(commit=False)
            product.seller = request.user
            product.save()
            messages.success(request, 'Product created successfully!')
            return redirect('store:product_detail', pk=product.pk)
    else:
        form = ProductForm()
    
    return render(request, 'store/product_form.html', {
        'form': form, 
        'action': 'Create',
        'title': 'Add New Product'
    })


@login_required
@user_passes_test(is_admin, login_url='store:home')
def product_update(request, pk):
    
    product = get_object_or_404(Product, pk=pk)
    
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, 'Product updated successfully!')
            return redirect('store:product_detail', pk=product.pk)
    else:
        form = ProductForm(instance=product)
    
    return render(request, 'store/product_form.html', {
        'form': form, 
        'action': 'Update',
        'title': f'Edit {product.name}'
    })


@login_required
@user_passes_test(is_admin, login_url='store:home')
def product_delete(request, pk):
    
    product = get_object_or_404(Product, pk=pk)
    
    if request.method == 'POST':
        product.delete()
        messages.success(request, 'Product deleted successfully!')
        return redirect('store:product_list')
    
    return render(request, 'store/product_confirm_delete.html', {
        'product': product,
        'title': f'Delete {product.name}'
    })


def register(request):
    if request.user.is_authenticated:
        messages.info(request, 'You are already logged in.')
        return redirect('store:home')

    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            try:
                user = form.save()
                # Create a cart for the new user
                Cart.objects.create(user=user)
                messages.success(request, 'Your account has been created successfully! Please log in.')
                return redirect('login')
            except Exception as e:
                messages.error(request, 'An error occurred during registration. Please check the form and try again.')
    else:
        form = CustomUserCreationForm()
    
    context = {
        'form': form,
        'title': 'Create Your Account - Bjorn-Tech',
    }
    return render(request, 'registration/register.html', context)


@login_required
def profile(request):
    if request.method == 'POST':
        # Handle profile update
        user = request.user
        user.first_name = request.POST.get('first_name', user.first_name)
        user.last_name = request.POST.get('last_name', user.last_name)
        user.email = request.POST.get('email', user.email)
        user.save()
        messages.success(request, 'Your profile has been updated successfully!')
        return redirect('store:profile')
    
    context = {
        'title': 'My Profile - Bjorn-Tech',
    }
    return render(request, 'store/profile.html', context)


@login_required
def change_password(request):
    if request.method == 'POST':
        form = PasswordChangeForm(request.user, request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)
            messages.success(request, 'Your password was successfully updated!')
            return redirect('store:profile')
        else:
            messages.error(request, 'Please correct the error below.')
    else:
        form = PasswordChangeForm(request.user)
    
    context = {
        'form': form,
        'title': 'Change Password - Bjorn-Tech',
    }
    return render(request, 'store/change_password.html', context)


@login_required
def cart(request):
    cart, created = Cart.objects.get_or_create(user=request.user)
    context = {
        'cart': cart,
        'title': 'Shopping Cart - Bjorn-Tech',
    }
    return render(request, 'store/cart.html', context)


@login_required
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, pk=product_id)
    
    if not product.is_in_stock:
        messages.error(request, 'Sorry, this product is out of stock.')
        return redirect('store:product_detail', pk=product_id)
    
    cart, created = Cart.objects.get_or_create(user=request.user)
    quantity = int(request.POST.get('quantity', 1))
    
    if quantity < 1:
        messages.error(request, 'Invalid quantity')
        return redirect('store:product_detail', pk=product_id)
    
    cart_item, created = CartItem.objects.get_or_create(
        cart=cart,
        product=product,
        defaults={'quantity': min(quantity, product.stock_quantity)}
    )
    
    if not created:
        new_quantity = min(cart_item.quantity + quantity, product.stock_quantity)
        if new_quantity != cart_item.quantity:
            cart_item.quantity = new_quantity
            cart_item.save()
            messages.success(request, f'Updated quantity for {product.name} in your cart.')
        else:
            messages.info(request, f'Maximum available quantity of {product.name} is already in your cart.')
    else:
        messages.success(request, f'Added {product.name} to your cart.')
    
    if 'next' in request.GET:
        return redirect(request.GET['next'])
    return redirect('store:cart')


@login_required
def update_cart_item(request, item_id):
    cart_item = get_object_or_404(CartItem, pk=item_id, cart__user=request.user)
    
    if request.method == 'POST':
        try:
            quantity = int(request.POST.get('quantity', 1))
            if quantity < 1:
                cart_item.delete()
                messages.success(request, f'Removed {cart_item.product.name} from your cart.')
            else:
                max_quantity = cart_item.product.stock_quantity
                cart_item.quantity = min(quantity, max_quantity)
                cart_item.save()
                messages.success(request, f'Updated quantity for {cart_item.product.name}.')
        except (ValueError, TypeError):
            messages.error(request, 'Invalid quantity')
    
    return redirect('store:cart')


@login_required
def remove_from_cart(request, item_id):
    cart_item = get_object_or_404(CartItem, pk=item_id, cart__user=request.user)
    product_name = cart_item.product.name
    cart_item.delete()
    messages.success(request, f'Removed {product_name} from your cart.')
    return redirect('store:cart')


@login_required
def checkout(request):
    cart = get_object_or_404(Cart, user=request.user)
    
    if request.method == 'POST':
        try:
            with transaction.atomic():
                # Create order
                order = Order.objects.create(
                    user=request.user,
                    total_amount=cart.total_price,
                    shipping_address=request.POST.get('shipping_address', ''),
                    payment_method=request.POST.get('payment_method', 'Credit Card')
                )
                
                # Move items from cart to order
                for item in cart.items.all():
                    OrderItem.objects.create(
                        order=order,
                        product=item.product,
                        quantity=item.quantity,
                        price=item.product.price
                    )
                
                # Clear the cart
                cart.items.all().delete()
                
                messages.success(request, 'Your order has been placed successfully!')
                return redirect('store:order_detail', order_id=order.id)
                
        except Exception as e:
            messages.error(request, f'An error occurred during checkout: {str(e)}')
            return redirect('store:cart')
    
    context = {
        'cart': cart,
        'title': 'Checkout - Bjorn-Tech',
    }
    return render(request, 'store/checkout.html', context)


@login_required
def order_list(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    context = {
        'orders': orders,
        'title': 'My Orders - Bjorn-Tech',
    }
    return render(request, 'store/order_list.html', context)


@login_required
def order_detail(request, order_id):
    order = get_object_or_404(Order, pk=order_id, user=request.user)
    
    # Check if all items have been reviewed
    can_review = all(
        not Review.objects.filter(
            user=request.user,
            product=item.product,
            order=order
        ).exists()
        for item in order.items.all()
    )
    
    context = {
        'order': order,
        'can_review': can_review,
        'title': f'Order {order.order_number} - Bjorn-Tech',
    }
    return render(request, 'store/order_detail.html', context)


@login_required
def create_review(request, product_id):
    product = get_object_or_404(Product, pk=product_id)
    
    # Check if user has purchased the product
    has_ordered = OrderItem.objects.filter(
        order__user=request.user,
        product=product
    ).exists()
    
    if not has_ordered:
        messages.error(request, 'You can only review products you have purchased.')
        return redirect('store:product_detail', pk=product_id)
    
    # Check if user has already reviewed this product
    existing_review = Review.objects.filter(
        user=request.user,
        product=product
    ).first()
    
    if request.method == 'POST':
        form = ReviewForm(request.POST, instance=existing_review)
        if form.is_valid():
            review = form.save(commit=False)
            review.user = request.user
            review.product = product
            review.save()
            
            # Update product rating
            product_rating = product.reviews.aggregate(models.Avg('rating'))['rating__avg']
            product.average_rating = product_rating or 0
            product.save()
            
            messages.success(request, 'Thank you for your review!')
            return redirect('store:product_detail', pk=product_id)
    else:
        form = ReviewForm(instance=existing_review)
    
    context = {
        'form': form,
        'product': product,
        'title': f'Review {product.name} - Bjorn-Tech',
    }
    return render(request, 'store/review_form.html', context)
