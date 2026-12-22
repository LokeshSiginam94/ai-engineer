distance = float(input("Enter distance: "))
unit = input("Enter unit (km or mile): ")

if unit == "km":
    dis = distance * 0.621371
    print(round(dis, 2), "miles")

elif unit == "mile":
    dis = distance / 0.621371
    print(round(dis, 2), "km")

else:
    print("Invalid unit")