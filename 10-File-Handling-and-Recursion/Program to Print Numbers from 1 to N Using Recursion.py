def print_numbers(n):
    if n == 0:          # base case
        return
    print_numbers(n - 1)
    print(n, end=" ")
print(print_numbers(5))
