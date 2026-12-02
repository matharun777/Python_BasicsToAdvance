def flatten_one(L):
    if L == []:                # base case
        return []

    first = L[0]
    rest = L[1:]

    if isinstance(first, list):
        return first + flatten_one(rest)
    else:
        return [first] + flatten_one(rest)
