x=int(input("enter x cocrdinate:"))
y=int(input("enter y coordinate:"))
if x>0 and y>0:
    print("I")
elif x<0 and y>0:
    print("II")
elif x<0 and y<0:
    print("III")
elif x>0 and y<0:
    print("IV")
elif x==0 and y==0:
    print("origin")
else:
    print("axis")
    
    
