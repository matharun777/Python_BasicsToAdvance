num1=int(input("enter 1st number:"))
num2=int(input("enter 2nd number:"))
if num1>=0 and num2>=0:
    print("both positive")
elif num1>=0 and num2<0:
    print("at least one non positive")
elif num2>=0 and num1<0:
    print("at least one non positive")
else:
    print("both negative")

