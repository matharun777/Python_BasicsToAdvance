h=5
for i in range(1,h+1):
    print(" "*(h-i),end="")
    print("* "*i)

for j in range(h-1,0,-1):
    print(" "*(h-j),end="")
    print("* "*j)
