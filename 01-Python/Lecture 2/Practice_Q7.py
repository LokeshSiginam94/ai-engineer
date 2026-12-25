# Accept the number of electricity units consumed (a whole number) and 
# calculate the bill according to these
# flat-rate rules:
# Units consumed Rate per unit
# 0–100 ₹3
# 101–200 ₹5
# 201–300 ₹7
# Above 300 ₹10
# Add a fixed charge of ₹100 and display the final bill.
# Reject negative units

units=int(input("Enter the no of units consumed:"))
if(units>=0 and units<=100):
    print((units*3)+100)
elif(units>=101 and units<=200):
    print((units*5)+100)
elif(units>=201 and units<=300):
    print((units*7)+100)
elif(units>300):
    print((units*10)+100)
else:
    print("Enter the Valid units")

