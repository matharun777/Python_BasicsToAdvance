w=input("enter a word:")
cv=0
cc=0
for i in w:
    if i in "AEIOUaeiou":
        cv+=1
    else:
        cc+=1
print(cv,cc)
