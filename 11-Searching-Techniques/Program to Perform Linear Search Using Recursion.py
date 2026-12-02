def search(lst, target, i):
    if i == len(lst):        # base case: not found
        return -1
    if lst[i] == target:    # base case: found
        return i
    return search(lst, target, i + 1)   # recursive call

print(search([14, 27, 39, 41, 56, 72], 41, 0))
