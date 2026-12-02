def mark(l):
    high=max(l)
    low=min(l)
    avg=sum(l)/len(l)
    return high,low,avg
print(mark([1,2,3,4,5]))
