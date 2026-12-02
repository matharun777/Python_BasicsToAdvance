s = input("Enter a string: ")
words = s.split()
capitalized_words = []
for word in words:
    
    capitalized_words.append(word[0].upper() + word[1:])
result = " ".join(capitalized_words)
print(f"Capitalized string: {result}")
