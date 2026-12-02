ts=0
ta=0
while True:
    ns=int(input("enter number of subjects:"))
    if ns==0:
        break
    elif ns<2:
        ta+=ns*500
        ts+=1
    elif ns>=3 and ns<5:
        ta+=ns*400
        ts+=1
    else:
        ta+=ns*300
        ts+=1
print(ts)
print(ta)
       
