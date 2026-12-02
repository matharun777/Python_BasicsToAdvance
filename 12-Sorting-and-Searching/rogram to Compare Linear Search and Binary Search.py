mark=int(input("enter mark:"))
marks=[45, 78, 12, 56, 89, 34, 67, 23]

def linear(l,t):
    count_l=0
    for i in range(len(l)):
        if l[i]==t:
            count_l+=1
            return i
    return -1,count_l
print(linear(marks,mark))

def bubble(l):
    for i in range(len(l)):
        for j in range(len(l)-1-i):
            if l[j]>l[j+1]:
                t=l[j]
                l[j]=l[j+1]
                l[j+1]=t
bubble(marks)              
print(marks)

def binary(l,t):
    hi=len(l)-1
    lo=0
    count_b=0
    while lo<=hi:
        mid=(lo+hi)//2
        if l[mid]==t:
            count_b+=1
            return mid
        elif l[mid]>t:
            count_b+=1
            hi=mid-1
        else:
            count_b+=1
            lo=mid+1
    return -1,count_b
print(binary(marks,mark))

        
            
