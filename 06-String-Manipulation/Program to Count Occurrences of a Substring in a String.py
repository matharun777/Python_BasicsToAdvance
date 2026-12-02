s = input("Enter the main string: ")
substring = input("Enter the substring: ")
count = 0
for i in range(len(s) - len(substring) + 1):
    
    if s[i:i+len(substring)] == substring:
        
        count += 1
print(f"'{substring}' appears {count} times in the string")
