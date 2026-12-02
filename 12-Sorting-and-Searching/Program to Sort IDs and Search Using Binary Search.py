def bubble(l):
    for i in range(len(l)):
        for j in range(len(l)-1-i):
            if l[j]>l[j+1]:
                t=l[j]
                l[j]=l[j+1]
                l[j+1]=t
id=int(input("enter id:"))
l=[3021, 1180, 2219, 4502,
1990, 3801, 2755]
def binary(l,t):
    lo=0
    hi=len(l)-1
    while lo<=hi:
        mid=(lo+hi)//2
        if l[mid]==t:
            return mid
        elif l[mid]>t:
            hi=mid-1
        else:
            lo=mid+1
    return -1

bubble(l)
print(l)
print(binary(l,id))
