# Start with number = 10. Perform the following operations sequentially:
#  multiply by 5, divide by 2, find the
# remainder when divided by 3 and square the result.

number=10

#multiply by 5
number*=5 
print(number) #50

#divide by 2
number/=2
print(number) #25.0

number%=3
print("Result=",number*number)
