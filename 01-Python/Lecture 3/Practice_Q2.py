# Given the weekly sales data (Monday to Sunday):
# sales = [1200, 2500, 1800, 3200, 2100, 4500, 3800]
# Display the first day's sales, last day's sales, 
# first three days' sales, last three days' sales and 
# sales from Tuesday to Friday.
# Hint: Positive indexing, negative indexing, list slicing.
# Topic 2: List Methods – Adding & Removing


sales = [1200, 2500, 1800, 3200, 2100, 4500, 3800]
print("Sales on First Day:",sales[0])
print("Sales on last Day:",sales[-1])
print("First three days sales:",sales[:3])
print("Last three days sales:",sales[-3:])
print("Sales from tuesday to friday:",sales[1:5])