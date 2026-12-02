source_file = "source_image.jpg"
destination_file = "copy_image.jpg"

with open(source_file, "rb") as src:
    data = src.read()

with open(destination_file, "wb") as dest:
    dest.write(data)

print("Binary file copied successfully.")
