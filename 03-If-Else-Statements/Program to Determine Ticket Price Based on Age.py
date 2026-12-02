age=int(input("enter age:"))
if age<12:
    print("free")
elif age>=12 and age<=17:
    print("100")
elif age>=18 and age<=59:
    print("200")
else:
    print("150")
