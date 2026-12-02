l=[]
n=int(input("enter number of products:"))
for i in range(n):
    p=float(input("enter rate:"))
    l.append(p)

def insert(l):
    for i in range(len(l)):
        key=l[i]
        j=i-1
        while j>=0 and l[j]>key:
            l[j+1]=l[j]
            j=j-1
        l[j+1]=key


def binary(l,t,hi,lo):
    mid=(lo+hi)//2
    if l[mid]==t:   
       return mid
    elif l[mid]>t:
       return binary(l,t,lo,mid-1)
    else:
        return binary(l,t,mid+1,hi)
    return -1

t=float(input("enter rate to be searched:"))
insert(l)
print(l)
print(binary(l,t,0,len(l)-1))
