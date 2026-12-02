import os

filename = "data.txt"

if os.path.exists(filename):
    print("File found. Contents of the file:")
    with open(filename, "r") as file:
        print(file.read())
else:
    print("File not found")
