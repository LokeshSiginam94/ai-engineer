# Given the customer queue:
# queue = ["Ravi", "Kiran", "Arjun", "Sai"]
# A new customer named Lokesh joins the queue.
# A priority customer named Rahul joins at the beginning.
# Serve the first customer,
# remove Arjun because he cancelled his appointment,
# and display the remaining
# customers.
# Hint: append(), insert(), pop(), remove().

queue = ["Ravi", "Kiran", "Arjun", "Sai"]
queue.append("Lokesh")
queue.insert(0,"Rahul")
queue.pop(0)
queue.remove("Arjun")

print(queue)