str="amma appa atha magnificent"
lw=""
str=str.split()
for i in str:
    if len(i)>len(lw):
        lw=i
print(lw)
