"""Accept the student's name and marks in five subjects (each out of 100) from the user.
Calculate and display the total marks, average marks, percentage and
whether the percentage is at least 75%"""

name=input("Enter Your Name:")

maths=float(input("Enter your maths marks:"))
physics=float(input("Enter your physics marks:"))
chemistry=float(input("Enter your chemistry marks:"))
social=float(input("Enter your Social marks:"))
science=float(input("Enter the science marks:"))

total=maths+physics+chemistry+social+science
average=total/5
percentage=(total/500)*100
print("---Student Details---")
print("Hello",name)
print("Your Total is :", total)
print("Your average is:",average)
print("Your percentage is",percentage)
print("Percent is atleast 75%",percentage>=75)