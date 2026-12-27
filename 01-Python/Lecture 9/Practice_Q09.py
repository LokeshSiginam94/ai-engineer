# Q9. 2D Vector Operations System
# Create a class named Vector that stores two coordinates, x and y.
# Implement operator overloading for addition and subtraction of two vectors
# using + and -, and multiplication of a vector by a number using *.
# Create display() to display the resulting vector. Test (4, 6) and (2, 3)
# with multiplier 3.
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)
    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y)
    def __mul__(self, number):
        return Vector(self.x * number, self.y * number)
    def display(self):
        print(f"({self.x}, {self.y})")
v1 = Vector(4, 6)
v2 = Vector(2, 3)
print("Addition:")
(v1 + v2).display()
print("Subtraction:")
(v1 - v2).display()
print("Multiplication:")
(v1 * 3).display()
