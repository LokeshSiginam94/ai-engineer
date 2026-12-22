price=int(input("Enter the original price:"))
discount=int(input("Enter the disount:"))

discount_price=price*((discount/100))
final_price=price-discount_price
print("The FINAL PRICE IS :",final_price)