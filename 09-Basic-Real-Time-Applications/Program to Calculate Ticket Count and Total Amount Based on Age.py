tv=0
ta=0
while True:
    age=int(input("enter age:"))
    if age == -1:
        break
    elif age<5:
        print("free")
        tv+=1
        ta+=0
    elif age>=5 and age<12:
        print(100)
        tv+=1
        ta+=100
    elif age>=13 and age<59:
        print(200)
        tv+=1
        ta+=200
    else:
        print(120)
        tv+=1
        ta+=120
print(tv)
print(ta)
