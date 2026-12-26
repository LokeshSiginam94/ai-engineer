# Create a dictionary containing 
# an employee's name, ID, salary, skills (list) and experience.
# Perform the following operations:
# • Display the name and skills.
# • Increase the salary by 15%.
# • Add a new key called department.
# • Add "Machine Learning" to the skills list.
# • Display the updated dictionary and total number of keys.
# Hint: Key-value pairs, assignment, append(), len().

emp={
    "name":"Lokesh",
    "ID":1234,
    "salary":25000,
    "skills":["python","SQL","ML & DL","LLM","RAGs"],
    "experience":2
}

print(emp["name"],emp["skills"])
emp.update({"salary": emp["salary"] * 1.15})
emp["department"]="Machine Learning"
emp["skills"].append("Machine Learning")
print(emp)
print(type(emp))
print(len(emp))
