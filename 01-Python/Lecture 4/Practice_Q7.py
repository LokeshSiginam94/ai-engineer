# Remove duplicate customer IDs.
# • Display the unique customer IDs.
# • Calculate the total number of duplicate entries.
# • Calculate the percentage of duplicate entries.
# • Add a new customer with ID 106.
# • Remove customer 104.
# Hint: set(), len(), add(), remove()

customers = [101, 102, 103, 101, 104, 102, 105, 103]

# Remove duplicate customer IDs
unique_customers = set(customers)

# Calculate duplicate entries and their percentage
duplicate_count = len(customers) - len(unique_customers)
duplicate_percentage = (duplicate_count / len(customers)) * 100

# Add and remove customers
unique_customers.add(106)
unique_customers.remove(104)

print("Unique customer IDs:", unique_customers)
print("Total duplicate entries:", duplicate_count)
print("Percentage of duplicate entries:", duplicate_percentage)
