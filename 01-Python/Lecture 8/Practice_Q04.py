# Q4. Product Discount Management
# Create a class named Product with a common discount of 10% as a class attribute.
# Create three products: Laptop 50000, Mobile 20000, Headphones 2000.
# Assign a special discount of 20% only to the laptop using an instance attribute with the same name.
# Calculate the final price of each product.
# Verify that the other products still use the common discount.

class Product:
    discount = 10

    def __init__(self, name, price):
        self.name = name
        self.price = price

laptop = Product("Laptop", 50000)
mobile = Product("Mobile", 20000)
headphones = Product("Headphones", 2000)
laptop.discount = 20
# Instance discount shadows the class discount only for the laptop.
for product in (laptop, mobile, headphones):
    final_price = product.price * (100 - product.discount) / 100
    print(product.name + ":", final_price)