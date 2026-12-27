# Q6. Binary File Copier
# Take a sample image named photo.png.
# Open it in binary read mode and read its binary data.
# Create photo_copy.png and write the binary data to it.
# Display the number of bytes copied and verify both images open correctly.
# Place photo.png in the working directory before running.
with open("photo.png", "rb") as source:
    data = source.read()
with open("photo_copy.png", "wb") as target:
    target.write(data)
print("Bytes copied:", len(data))
# Compare the bytes; also open both images in an image viewer to verify.
with open("photo_copy.png", "rb") as copied:
    print("Bytes match:", copied.read() == data)