l=[]
n=int(input("enter number of books:"))
for i in range(n):
    tit=input("enter title:")
    name=input("enter name:")
    l.append([tit,name])

def bubble(l):
    for i in range(len(l)):
        for j in range(len(l)-1-i):
            if l[j][0]>l[j+1][0]:
                l[j], l[j+1] = l[j+1], l[j]


def binary(l,t,hi,lo):
    mid=(lo+hi)//2
    while lo<=hi:
        if l[mid][0]==t:
            return mid
        elif l[mid][0]>t:
            return binary(l,t,lo,mid-1)
        else:
            return binary(l,t,mid+1,hi)
    return -1

title=input("enter title:")
bubble(l)
print(l)
print(binary(l,title,0,len(l)-1))
