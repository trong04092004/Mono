from django.contrib import admin
from .models import Address, Customer, Category, Book, Cart, CartItem

# Register your models here.
admin.site.register(Address)
admin.site.register(Customer)
admin.site.register(Category)
admin.site.register(Book)
admin.site.register(Cart)
admin.site.register(CartItem)
