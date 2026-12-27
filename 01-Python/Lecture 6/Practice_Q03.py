# Q3. Shopping Bill Calculator
# Create a function calculate_bill(price, quantity, discount=0, tax=18).
# Calculate the total product price. Apply the discount. Calculate tax on
# the discounted amount. Return the final payable amount.
# Test with default and custom arguments.
# Example: calculate_bill(500, 2) -> 1180.0
# calculate_bill(500, 2, 10, 5) -> 945.0

def calculate_bill(price, quantity, discount=0, tax=18):
    # Discount first, then calculate tax on the remaining amount.
    total = price * quantity
    discounted = total - total * discount / 100
    return discounted + discounted * tax / 100

print(calculate_bill(500, 2))
print(calculate_bill(500, 2, 10, 5))