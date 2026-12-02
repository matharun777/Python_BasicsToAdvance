def linear(l,t,i):
    if i>=len(l):
        return -1
    elif l[i]==t:
        return i
    else:
        return linear(l,t,i+1)

def bubble(l):
    for i in range(len(l)):
        for j in range(len(l)-1-i):
            if l[j]>l[j+1]:
                t=l[j]
                l[j]=l[j+1]
                l[j+1]=t

def binary(l,t,lo,hi):
    mid=(lo+hi)//2
    if l[mid]==t:
        return mid
    elif l[mid]>t:
        return binary(l,t,lo,mid-1)
    else:
        return binary(l,t,mid+1,hi)
    return -1

l=["Mouse",
"Laptop", "Charger", "Keyboard", "Monitor", "Adapter"]
t="Charger"
print(linear(l,t,0))
bubble(l)
print(l)
print(binary(l,t,0,len(l)-1))
