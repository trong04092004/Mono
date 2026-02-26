from .models import Customer, Cart, CartItem, Book, Address
from django.contrib.auth.models import User

# -------- CustomerDAO --------
class CustomerDAO:
    def register(self, username, password, email):
        """Register a new customer"""
        try:
            user = User.objects.create_user(
                username=username,
                password=password,
                email=email
            )
            return Customer.objects.create(user=user)
        except Exception as e:
            print(f"Error registering user: {e}")
            return None

    def login(self, username, password):
        """Authenticate user login"""
        from django.contrib.auth import authenticate
        try:
            user = authenticate(username=username, password=password)
            return user
        except Exception as e:
            print(f"Error during login: {e}")
            return None

    def view_cart(self, customer):
        """Get customer's cart"""
        try:
            return Cart.objects.filter(customer=customer).first()
        except Exception as e:
            print(f"Error viewing cart: {e}")
            return None

    def update_address(self, customer, num, street, city):
        """Update customer address"""
        try:
            address, _ = Address.objects.get_or_create(
                num=num,
                street=street,
                city=city
            )
            customer.address = address
            customer.save()
            return customer
        except Exception as e:
            print(f"Error updating address: {e}")
            return None

    def get_customer_info(self, user):
        """Get customer information"""
        try:
            return Customer.objects.get(user=user)
        except Exception as e:
            print(f"Error getting customer info: {e}")
            return None


# -------- OrderDAO --------
class OrderDAO:
    def add_to_cart(self, customer, book_id, quantity):
        """Add item to customer's cart"""
        try:
            cart, _ = Cart.objects.get_or_create(customer=customer)
            book = Book.objects.get(id=book_id)
            
            if book.stock >= quantity:
                item, created = CartItem.objects.get_or_create(
                    cart=cart,
                    book=book,
                    defaults={'quantity': quantity}
                )
                if not created:
                    item.quantity += quantity
                    item.save()
                return True
            else:
                print(f"Insufficient stock for {book.title}")
                return False
        except Exception as e:
            print(f"Error adding to cart: {e}")
            return False

    def update_cart(self, item_id, quantity):
        """Update quantity of item in cart"""
        try:
            item = CartItem.objects.get(id=item_id)
            if quantity > 0:
                if item.book.stock >= quantity:
                    item.quantity = quantity
                    item.save()
                    return True
                else:
                    print(f"Insufficient stock")
                    return False
            else:
                item.delete()
                return True
        except Exception as e:
            print(f"Error updating cart: {e}")
            return False

    def clear_cart(self, customer):
        """Clear all items from customer's cart"""
        try:
            cart = Cart.objects.get(customer=customer)
            CartItem.objects.filter(cart=cart).delete()
            return True
        except Exception as e:
            print(f"Error clearing cart: {e}")
            return False

    def get_cart_total(self, customer):
        """Calculate total price of cart"""
        try:
            cart = Cart.objects.get(customer=customer)
            items = CartItem.objects.filter(cart=cart)
            total = sum(item.book.price * item.quantity for item in items)
            return total
        except Exception as e:
            print(f"Error calculating total: {e}")
            return 0


# -------- BookDAO --------
class BookDAO:
    def update_book(self, book_id, stock):
        """Update book stock"""
        try:
            book = Book.objects.get(id=book_id)
            book.stock = stock
            book.save()
            return book
        except Exception as e:
            print(f"Error updating book: {e}")
            return None

    def get_book(self, book_id):
        """Get book by id"""
        try:
            return Book.objects.get(id=book_id)
        except Exception as e:
            print(f"Error getting book: {e}")
            return None

    def get_books_by_category(self, category):
        """Get all books in a category"""
        try:
            return Book.objects.filter(category__type=category)
        except Exception as e:
            print(f"Error getting books by category: {e}")
            return []

    def search_books(self, query):
        """Search books by title or author"""
        try:
            return Book.objects.filter(
                title__icontains=query
            ) | Book.objects.filter(author__icontains=query)
        except Exception as e:
            print(f"Error searching books: {e}")
            return []
