def bin(l,t):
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
print(bin( [101, 124, 139, 188, 203, 217, 245, 299],203))
