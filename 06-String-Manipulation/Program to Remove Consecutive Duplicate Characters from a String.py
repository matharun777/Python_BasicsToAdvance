s = input("Enter a string: ")

result = ""

for ch in s:
    if result == "" or ch != result[-1]:
        result += ch

print("After removing consecutive duplicates:", result)
