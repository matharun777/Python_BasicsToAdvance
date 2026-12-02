def recursive_sum(L):
    if L==[]:
        return 0
    else:
        return L[0]+recursive_sum(L[1:])
print(recursive_sum([1,2,3]))
