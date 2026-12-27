# Q10. E-Commerce Order Comparison System
# Create an Order class with order ID, product name, product price and quantity.
# Create a total_price property that calculates the complete order value.
# Overload >, < and == to compare orders by total price; overload + to
# return the combined total price of two orders.
# Test keyboard at 1500 x 2 and mouse at 800 x 3.
class Order:
    def __init__(self, order_id, product_name, product_price, quantity):
        self.order_id = order_id
        self.product_name = product_name
        self.product_price = product_price
        self.quantity = quantity
    @property
    def total_price(self):
        return self.product_price * self.quantity
    def __gt__(self, other):
        return self.total_price > other.total_price
    def __lt__(self, other):
        return self.total_price < other.total_price
    def __eq__(self, other):
        return self.total_price == other.total_price
    def __add__(self, other):
        # Addition returns a combined value, not a new order.
        return self.total_price + other.total_price
order1 = Order(1, "Keyboard", 1500, 2)
order2 = Order(2, "Mouse", 800, 3)
print("Order 1 total:", order1.total_price)
print("Order 2 total:", order2.total_price)
print("Order 1 > Order 2:", order1 > order2)
print("Order 1 < Order 2:", order1 < order2)
print("Order 1 == Order 2:", order1 == order2)
print("Combined order value:", order1 + order2)
