# 1. Break

for i in range(1, 21):
    if i == 11:
        break
    print(i)


# 2. Continue

for i in range(1, 31):
    if i % 3 == 0:
        continue
    print(i)


# 3. Pass

def train_model():
    pass

train_model()
print("Program completed")


# 4. Password Checker

while True:
    password = input("Enter your password: ")

    if password == "AI123":
        print("Access granted")
        break

    print("Incorrect password. Try again.")


# 5. Dataset Cleaning

data = [10, -5, 20, -8, 0, 30, -2, 40]

for value in data:
    if value < 0:
        continue
    print(value)