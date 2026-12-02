def data(val):
    l=list()
    s=set()
    d=dict()
    
    for i in val:
        l.append(i**2)
    for j in val:
        if j%2==0:
            s.add(j)
    for k in val:
        d[k]=k**3
    return l,s,d
a,b,c=data([1,2,3])
print(a,b,c)
        
        
