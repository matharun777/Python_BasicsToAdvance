try:
    file = open("missing.txt", "r")
    print(file.read())

except FileNotFoundError:
    print("Error: The file 'missing.txt' was not found.")

finally:
    print("File operation completed.")
