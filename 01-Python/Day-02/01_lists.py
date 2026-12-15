languages = ["html", "java", "c", "c++", "javascript"]

print(languages[0])
print(languages[-1])

languages.append("python")
languages.remove("html")
print(languages)

numbers = [45, 20, 85, 10, 60]

print("Max:", max(numbers))
print("Min:", min(numbers))
print("Sum:", sum(numbers))

numbers.sort()
print("Ascending:", numbers)

numbers.sort(reverse=True)
print("Descending:", numbers)

print(numbers[::-1])