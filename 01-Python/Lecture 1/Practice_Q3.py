# Product prices
price_of_shirt = 800
price_of_jeans = 1200

# Get quantities from the customer
shirts = int(input("Number of shirts bought: "))
jeans = int(input("Number of jeans bought: "))

# Calculate subtotal
sub_total = (price_of_shirt * shirts) + (price_of_jeans * jeans)

# Calculate 10% discount
discount = sub_total * (10 / 100)

# Calculate amount after discount
amount_after_discount = sub_total - discount

# Calculate 18% GST
gst = amount_after_discount * (18 / 100)

# Calculate final payable amount
final_payable_amount = amount_after_discount + gst

# Display bill details
print("\n--- Customer Bill ---")
print("Subtotal:", sub_total)
print("Discount:", round(discount, 2))
print("Amount after discount:", round(amount_after_discount, 2))
print("GST:", round(gst, 2))
print("Final payable amount:", round(final_payable_amount, 2))