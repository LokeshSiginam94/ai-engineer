# Accept a product name and purchase quantity.
# • Check whether the product exists.
# • Check whether sufficient stock is available.
# • Calculate the purchase amount.
# • Reduce the available stock after a successful purchase.
# • Display the updated inventory.
# Hint: get(), nested dictionaries, nested conditions.

inventory = {
 "Laptop": {"price": 50000, "stock": 5},
 "Mouse": {"price": 500, "stock": 20},
 "Keyboard": {"price": 1500, "stock": 10}
}

product=input("Enter the product:")
quantity=int(input("Enter the quantity:"))

item = inventory.get(product)

if item is None:
    print("Product not available")
else:
    print("Product is Avaliable")
    if quantity > item["stock"]:
        print("Insufficient stock")
    else:
        print("Stock Avaliable")
        
        total = item["price"] * quantity
        item["stock"] -= quantity
        print("Purchase Amount:", total)
        print(inventory)

