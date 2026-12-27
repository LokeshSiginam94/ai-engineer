# Q5. File Mode Experiment
# Create three separate files containing ABCDEFGHIJ.
# Open the first using r+ and write XYZ.
# Open the second using w+ and write XYZ.
# Open the third using a+ and write XYZ.
# Close and reopen each file to display its final content.
# Expected: r+ = XYZDEFGHIJ, w+ = XYZ, a+ = ABCDEFGHIJXYZ
# Initialize the three files with identical contents.
names = ["rplus.txt", "wplus.txt", "aplus.txt"]
for name in names:
    with open(name, "w") as file:
        file.write("ABCDEFGHIJ")
# r+ overwrites from the beginning without truncating.
with open(names[0], "r+") as file:
    file.write("XYZ")
# w+ truncates first; a+ appends to the end.
with open(names[1], "w+") as file:
    file.write("XYZ")
with open(names[2], "a+") as file:
    file.write("XYZ")
# The with blocks close the files; reopen them for display.
for name in names:
    with open(name, "r") as file:
        print(name, ":", file.read())