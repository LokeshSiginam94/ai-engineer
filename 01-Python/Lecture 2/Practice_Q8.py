# Accept an integer from the user and determine:
# • Whether it is positive, negative or zero.
# • Whether it is even or odd.
# • Whether it is divisible by 7.
# Display all three results.
# Hint: Independent if statements, if-elif-else, %.

number=int(input("Enter the number:"))
if(number>0):
    print("Positive:")
elif(number<0):
    print("Negative:")
else:
    print("Zero")

if(number%2==0):
    print("Even")
else:
    print("Odd")

if(number%7==0):
    print("Divisible by 7")
else:
    print("Not divisible by 7")    