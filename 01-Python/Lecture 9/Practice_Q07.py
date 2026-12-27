# Q7. Dynamic Product Price Calculator
# Create a class named Product with product name, original price, discount
# percentage and GST percentage. Use the @property decorator to create
# discount_amount, discounted_price, gst_amount and final_price.
# Whenever the original price or discount percentage changes, the final
# price should reflect the latest values without manually calling methods.
# Example: Laptop, price 50000, discount 10%, GST 18%. Change discount to 20%.
class Product:
    def __init__(self, name, original_price, discount_percentage, gst_percentage):
        self.name = name
        self.original_price = original_price
        self.discount_percentage = discount_percentage
        self.gst_percentage = gst_percentage
    @property
    def discount_amount(self):
        return self.original_price * self.discount_percentage / 100
    @property
    def discounted_price(self):
        return self.original_price - self.discount_amount
    @property
    def gst_amount(self):
        return self.discounted_price * self.gst_percentage / 100
    @property
    def final_price(self):
        # Properties recompute using the current values.
        return self.discounted_price + self.gst_amount
product = Product("Laptop", 50000, 10, 18)
print("Discount amount:", product.discount_amount)
print("Discounted price:", product.discounted_price)
print("GST amount:", product.gst_amount)
print("Final price:", product.final_price)
product.discount_percentage = 20
print("Updated final price:", product.final_price)
