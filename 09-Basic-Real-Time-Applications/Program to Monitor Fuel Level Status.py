tl=50
while True:
    l=int(input("enter litres:"))
    tl-=l
    if tl==0 or l==0:
        break
    if tl>20:
        print("safe")
    elif tl<20 and tl>=10:
        print("low")
    elif tl<10:
        print("critical")
        
