# 1. Student Details

name = input("Enter your name: ")
age = int(input("Enter your age: "))
clg = input("Enter your college name: ")
department = input("Enter your department: ")

print(f"Welcome {name}")
print("-------- Check your details --------")
print("Your age is:", age)
print("Your college name is:", clg)
print(f"You are from the {department} department")


# 2. Full Name

first_name = input("Enter your first name: ")
last_name = input("Enter your last name: ")

print(f"Welcome {first_name} {last_name}")


# 3. Separator

print("Python", "SQL", "Git", "AI", "ML", sep=" | ")


# 4. End Parameter

print("I", end=" ")
print("am", end=" ")
print("learning", end=" ")
print("Python")


# 5. Career Details

user_name = input("Enter your name: ")
fav_programming = input("Enter your favourite programming language: ")
career_goal = input("Enter your career goal: ")

print(f"Hi {user_name}\n"
      f"Your favourite programming language is {fav_programming}\n"
      f"Your goal is {career_goal}")