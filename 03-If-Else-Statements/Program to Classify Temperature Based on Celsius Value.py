temp=float(input("enter temperature in celcius:"))
if temp<0:
    print("freezing")
elif temp>=0 and temp<=15:
    print("cold")
elif temp>=15 and temp<=30:
    print("warm")
else:
    print("hot")
