# Given the product prices:
# prices = {"Laptop": 55000, "Mouse": 500, "Keyboard": 1500}
# Accept a product name and quantity from the user.
# • Retrieve the product price safely.
# • Calculate the total amount.
# • Apply a 10% discount if the amount exceeds ₹5,000.
# • Display "Product not available" for an invalid product name.
# Hint: get(), arithmetic operators, if-else.

prices = {"Laptop": 55000, "Mouse": 500, "Keyboard": 1500}

product=input("Enter the Product Names:(Laptop,Mouse,Keyboard)")
quantity=int(input("Ente the quantity of the product:"))

price = prices.get(product)

if price is None:
    print("Product not available")
else:
    total = price*quantity

    if total > 5000:
        Discount_Amount = total*(10/100)
        print("Final Amount",total-Discount_Amount)
    else:
        print("Final Amount",total)