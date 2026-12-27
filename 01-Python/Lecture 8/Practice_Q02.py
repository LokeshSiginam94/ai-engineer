# Q2. Mobile Phone Configuration
# Create a class named Mobile using a constructor that takes no arguments other than self.
# Initialize the following default attributes:
# Brand: Samsung; Battery: 100; Storage: 128 GB; Power status: False.
# Create two mobile objects. Change the first mobile's battery to 65 and power status to True.
# Display both objects' details and verify that changing one does not affect the other.

class Mobile:
    def __init__(self):
        # Each object receives its own attributes.
        self.brand = "Samsung"
        self.battery = 100
        self.storage = "128 GB"
        self.power_status = False

first = Mobile()
second = Mobile()
first.battery = 65
first.power_status = True

# The second object's values remain at their defaults.
for mobile in (first, second):
    print("Brand:", mobile.brand)
    print("Battery:", mobile.battery)
    print("Storage:", mobile.storage)
    print("Power status:", mobile.power_status)
    print()