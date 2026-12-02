sentence = input("Enter a sentence: ")

longest_word = ""
current_word = ""

for ch in sentence:
    if ch != " ":          # build word until space
        current_word += ch
    else:                  # space found → word ends
        if len(current_word) > len(longest_word):
            longest_word = current_word
        current_word = ""  # reset for next word

# Check last word (important)
if len(current_word) > len(longest_word):
    longest_word = current_word

print("Longest word:", longest_word)
