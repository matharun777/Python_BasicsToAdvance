'''def bin(l,t):
    hi=len(l)-1
    lo=0
    while lo<=hi:
        mid=(lo+hi)//2
        if l[mid]==t:
            return mid
        elif l[mid]>t:
            hi=mid-1
        else:
            lo=mid+1
    return -1
print(bin( [1101, 1120, 1155, 1180, 1250, 1302, 1420, 1501],1302))'''

def binr(l, t, lo, hi):
    if lo > hi:                 # base case: not found
        return -1

    mid = (lo + hi) // 2

    if l[mid] == t:
        return mid
    elif l[mid] > t:
        return binr(l, t, lo, mid - 1)   # search left half
    else:
        return binr(l, t, mid + 1, hi)   # search right half
print(binr( [1101, 1120, 1155, 1180, 1250, 1302, 1420, 1501],1302,0,8))

