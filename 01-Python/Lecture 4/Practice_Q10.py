# Given the following values:
# data = [10, 10.0, 20, 20.0, 10, 20]
# • Convert the list into a set and display its length.
# • Create another set that preserves integers and floats as separate entries.
# • Remove duplicate entries of the same value and data type.
# • Display the final set and its length.
# • Preserve the original numeric values without converting them into strings.
# Expected output (order may vary):
# Normal set: {10, 20}
# Normal set length: 2
# Type-preserved set:
# {('int', 10), ('float', 10.0),
#  ('int', 20), ('float', 20.0)}
# Unique typed values: 4
# Hint: Tuples inside sets, hashable values, data types. type(x).__name__ gives the type name as text; access
# items by index.

data = [10, 10.0, 20, 20.0, 10, 20]

normal_set = set(data)
print("Normal set:", normal_set)
print("Normal set length:", len(normal_set))

type_preserved_set = set()

for value in data:
    typed_value = (type(value).__name__, value)
    type_preserved_set.add(typed_value)

print("Type-preserved set:")
print(type_preserved_set)
print("Unique typed values:", len(type_preserved_set))