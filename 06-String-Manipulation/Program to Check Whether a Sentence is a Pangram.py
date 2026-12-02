sentence = input("Enter a sentence: ").lower()

alphabet = "abcdefghijklmnopqrstuvwxyz"
is_pangram = True

for ch in alphabet:
    if ch not in sentence:
        is_pangram = False
        break

if is_pangram:
    print("The sentence is a Pangram")
else:
    print("The sentence is NOT a Pangram")
