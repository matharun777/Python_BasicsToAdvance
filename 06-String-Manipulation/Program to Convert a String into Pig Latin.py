s = input("Enter a string: ")
vowels = "aeiouAEIOU"
words = s.split()
pig_latin_words = []
for word in words:
    
   if word[0] in vowels:
       
       pig_latin_words.append(word + "way")
else:
    
    pig_latin_words.append(word[1:] + word[0] + "ay")
result = " ".join(pig_latin_words)
print(f"Pig Latin: {result}")
