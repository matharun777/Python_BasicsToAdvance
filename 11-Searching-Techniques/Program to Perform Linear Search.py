def lin(l,t):
    for i in range(len(l)):
        if l[i]==t:
            return i
    return -1
print(lin([57, 12, 89, 33, 71, 46, 20, 95],33))
