ta=0
tv=0
while True:
    h=int(input("enter hours:"))
    if h==0:
        break
    elif h<2:
        ta+=50
        tv+=1
    elif h>=3 and h<5:
        ta+=100
        tv+=1
    elif h>=5 and h<8:
        ta+=100
        tv+=1
    else:
        ta+=200
        tv+=1
print(ta)
print(tv)

        
