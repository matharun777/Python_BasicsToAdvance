str="ApPa"
tstr=""
for i in str:
    if i.isupper():
        tstr+=i.lower()
    if i.islower():
        tstr+=i.upper()
print(tstr)
