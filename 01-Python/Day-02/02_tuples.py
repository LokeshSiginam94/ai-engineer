tup = (10, 20, 30, 20, 40)

print(tup[0])
print(tup[-1])

print(tup.count(20))
print(tup.index(30))

# Tuple unpacking
student = ("Lokesh", 21, 8.5)
name, age, cgpa = student
print(name, age, cgpa)

# Tuple to list conversion
numbers = list(tup)
numbers.append(5)
print(numbers)