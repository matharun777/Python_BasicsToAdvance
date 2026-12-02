def bubble(l):
    for i in range(len(l)):
        for j in range(len(l)-1-i):
            if l[j]>l[j+1]:
                t=l[j]
                l[j]=l[j+1]
                l[j+1]=t
                
name=input("enter name:")
list=["Meena","Arun", "Kavya", "Rishi", "Divya"]

def binary(l,t,hi,lo):
    mid=(hi+lo)//2
    if l[mid]==t:
        return mid
    elif l[mid]>t:
        return binary(l,t,lo,mid-1)
    else:
        return binary(l,t,mid+1,hi)
    return -1

bubble(list)
print(list)
print(binary(list,name,len(list)-1,0))
        
    
