def bin(l,t,lo,hi):
    mid=(lo+hi)//2
    if l[mid]==t:
        return mid
    elif l[mid]>t:
        return bin(l,t,mid+1,hi)
    else:
        return bin(l,t,mid-1,lo)
    return -1
print(bin([2200, 2750, 3000, 3499, 4200, 5000, 5700],3499,0,6))
