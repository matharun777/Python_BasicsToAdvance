ta=0
while True:
    n=int(input("enter item number:"))
    q=int(input("enter quantity:"))
    if n==0:
        break
    elif n==1:
        ta+=q*50
        print(50)
    elif n==2:
        ta+=q*100
        print(100)
    elif n==3:
        ta+=q*200
        print(200)
    else:
        print(250)
        ta+=q*250
print(ta)
        
