num=58342
gd=0
while num!=0:
    dig=num%10
    if dig>gd:
        gd=dig
    num=num//10
print(gd)
