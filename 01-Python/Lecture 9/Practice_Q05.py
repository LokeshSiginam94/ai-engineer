# Q5. Vehicle Rental Management System
# Create Vehicle with brand, model and rental price per day. ElectricCar
# inherits Vehicle and adds battery capacity and charging cost per day.
# Use super() to initialize the parent attributes and calculate the complete
# rental cost from the parent base cost plus charging cost.
class Vehicle:
    def __init__(self, brand, model, rental_price_per_day):
        self.brand = brand
        self.model = model
        self.rental_price_per_day = rental_price_per_day
    def rental_cost(self, days):
        return self.rental_price_per_day * days
class ElectricCar(Vehicle):
    def __init__(self, brand, model, rental_price_per_day, battery_capacity, charging_cost_per_day):
        # Initialize inherited attributes with super().
        super().__init__(brand, model, rental_price_per_day)
        self.battery_capacity = battery_capacity
        self.charging_cost_per_day = charging_cost_per_day
    def rental_cost(self, days):
        # Add charging costs to the parent base cost.
        return super().rental_cost(days) + self.charging_cost_per_day * days
# Example from the workbook: three days with a Tata Nexon EV.
car = ElectricCar("Tata", "Nexon EV", 2000, 40, 300)
days = 3
print("Base rental cost:", Vehicle.rental_cost(car, days))
print("Total charging cost:", car.charging_cost_per_day * days)
print("Final rental cost:", car.rental_cost(days))
