s="appa amma ATHA 123"
dc=0
uc=0
lc=0

for i in s:
    if i.isupper():
        uc+=1
    elif i.islower():
        lc+=1
    elif i.isdigit():
        dc+=1

print(dc,uc,lc)
