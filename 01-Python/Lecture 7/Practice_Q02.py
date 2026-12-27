# Q2. File Content Analyzer
# Create skills.txt with these lines: Python Programming, Machine Learning,
# Data Science, Artificial Intelligence.
# Read line by line and count lines, words and characters
# excluding spaces and newline characters.
# Expected: Total lines: 4; Total words: 8; Total characters: 65
# Write the four skill lines to a text file.
with open("skills.txt", "w") as file:
    file.write("Python Programming\nMachine Learning\nData Science\nArtificial Intelligence\n")
# Count words and characters while reading each line.
line_count = 0
word_count = 0
character_count = 0
with open("skills.txt", "r") as file:
    for line in file:
        line_count += 1
        words = line.split()
        word_count += len(words)
        for word in words:
            character_count += len(word)
print("Total lines:", line_count)
print("Total words:", word_count)
print("Total characters:", character_count)