from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from .dao import CustomerDAO, OrderDAO, BookDAO
from .models import Book, Customer, CartItem

customerDAO = CustomerDAO()
orderDAO = OrderDAO()
bookDAO = BookDAO()


def register_view(request):
    if request.method == 'POST':
        username = request.POST.get('username', '')
        password = request.POST.get('password', '')
        email = request.POST.get('email', '')
        
        if username and password and email:
            customerDAO.register(username, password, email)
            return redirect('login')
    return render(request, 'shop/register.html')


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username', '')
        password = request.POST.get('password', '')
        user = customerDAO.login(username, password)
        
        if user:
            login(request, user)
            return redirect('books')
        else:
            return render(request, 'shop/login.html', {'error': 'Invalid credentials'})
    return render(request, 'shop/login.html')


def logout_view(request):
    logout(request)
    return redirect('login')


def book_list(request):
    category = request.GET.get('category', None)
    if category:
        books = Book.objects.filter(category__type=category)
    else:
        books = Book.objects.all()
    return render(request, 'shop/books.html', {'books': books})


@login_required(login_url='login')
def add_to_cart(request, book_id):
    try:
        customer = Customer.objects.get(user=request.user)
        orderDAO.add_to_cart(customer, book_id, 1)
    except Customer.DoesNotExist:
        pass
    return redirect('cart')


@login_required(login_url='login')
def cart_view(request):
    try:
        customer = Customer.objects.get(user=request.user)
        cart = customerDAO.view_cart(customer)
        items = cart.cartitem_set.all() if cart else []
        total_price = sum(item.book.price * item.quantity for item in items)
        return render(request, 'shop/cart.html', {
            'items': items,
            'total_price': total_price,
            'cart': cart
        })
    except Customer.DoesNotExist:
        return redirect('login')


@login_required(login_url='login')
def update_cart_item(request, item_id):
    try:
        item = CartItem.objects.get(id=item_id)
        if request.method == 'POST':
            quantity = request.POST.get('quantity', 1)
            if int(quantity) > 0:
                orderDAO.update_cart(item_id, int(quantity))
            else:
                item.delete()
    except CartItem.DoesNotExist:
        pass
    return redirect('cart')


@login_required(login_url='login')
def remove_from_cart(request, item_id):
    try:
        item = CartItem.objects.get(id=item_id)
        item.delete()
    except CartItem.DoesNotExist:
        pass
    return redirect('cart')
