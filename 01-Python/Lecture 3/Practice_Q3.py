# Given the shopping cart:
# cart = ["Laptop", "Mouse", "Keyboard", "Mouse"]
# Perform the following operations:
# • Add "Monitor" at the end.
# • Insert "Headphones" at index 1.
# • Remove the first occurrence of "Mouse".
# • Remove the last product and display it separately.
# • Display the final cart and total number of products.
# Hint: append(), insert(), remove(), pop(), len().

cart = ["Laptop", "Mouse", "Keyboard", "Mouse"]
cart.append("Monitor")
cart.insert(1, "Headphones")
cart.remove("Mouse")
print("Removed product:", cart.pop())

print(cart)
print(len(cart))