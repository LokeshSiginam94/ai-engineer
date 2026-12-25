# Given the product code ELE20260045, extract and display:
# • Category: ELE
# • Manufacturing year: 2026
# • Product ID: 0045
# • First character: E
# • Last character: 5
# Hint: Positive indexing, negative indexing and slicing.

code="ELE20260045"
print("category:",code[:3])
print("Manufacturing Year:",code[3:7])
print("Product ID:",code[-4:len(code)])
print("First Character:",code[0])
print("Last Character:",code[-1])
