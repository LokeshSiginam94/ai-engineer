# Q9. Online Shopping Checkout System
# Create ShoppingCart to store products and prices. Add and remove products.
# Calculate subtotal, 10% discount at 5000 or more, and 18% GST after discount.
# checkout calls the calculations and displays the complete bill.

class ShoppingCart:
    def __init__(self):
        self.products = {}

    def add_product(self, name, price):
        self.products[name] = price

    def remove_product(self, name):
        self.products.pop(name, None)

    def calculate_subtotal(self):
        return sum(self.products.values())

    def calculate_discount(self):
        subtotal = self.calculate_subtotal()
        return subtotal * 0.10 if subtotal >= 5000 else 0

    def calculate_tax(self):
        return (self.calculate_subtotal() - self.calculate_discount()) * 0.18

    def checkout(self):
        subtotal = self.calculate_subtotal()
        discount = self.calculate_discount()
        tax = self.calculate_tax()
        print("Subtotal:", subtotal, "Discount:", discount, "GST:", tax)
        print("Final bill:", subtotal - discount + tax)

cart = ShoppingCart()
cart.add_product("Keyboard", 1500)
cart.add_product("Monitor", 8000)
cart.add_product("Mouse", 500)
cart.checkout()