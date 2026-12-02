tl=0
tamt=0
while True:
    l=int(input("litres:"))
    amt=l*105
    print(l,amt)
    tl+=l
    tamt+=amt
    if tamt>1000 or l==0:
        break
print(tamt,tl)
        
