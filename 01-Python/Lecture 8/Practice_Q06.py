# Q6. Inventory Management System
# Create a Product with ID, name, price and available stock.
# add_stock increases stock; sell_product reduces it if sufficient.
# update_price modifies price; get_inventory_value returns price * stock.
# display_details displays product information.

class Product:
    def __init__(self, product_id, name, price, stock):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.stock = stock

    def add_stock(self, quantity):
        self.stock += quantity

    def sell_product(self, quantity):
        if 0 <= quantity <= self.stock:
            self.stock -= quantity
        else:
            print("Invalid quantity or insufficient stock")

    def update_price(self, new_price):
        self.price = new_price

    def get_inventory_value(self):
        return self.price * self.stock

    def display_details(self):
        print("ID:", self.product_id, "Name:", self.name)
        print("Price:", self.price, "Stock:", self.stock)
        print("Inventory value:", self.get_inventory_value())

product = Product(1, "Keyboard", 1500, 20)
product.add_stock(10)
product.sell_product(8)
product.update_price(1200)
product.display_details()