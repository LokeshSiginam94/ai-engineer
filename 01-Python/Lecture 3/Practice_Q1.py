# Create a list containing the following employee details:
# ["Lokesh", 101, "AI Engineer", 35000, "Vijayawada"]
# Perform the following operations:
# • Display the employee name and designation.
# • Update the salary to ₹45,000.
# • Change the location to Hyderabad.
# • Display the total number of fields.
# • Display the updated employee record.
# Hint: Indexing, negative indexing, item assignment, len().

list=["Lokesh", 101, "AI Engineer", 35000, "Vijayawada"]
print("Employee Name:",list[0])
print("designation:",list[2])
list[3]=45000
list[-1]="Hyderabad"
print(len(list))
print(list)

