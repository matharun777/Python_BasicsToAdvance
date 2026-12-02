for i in range(10, 100):
    s = 0
    temp = i

    while temp > 0:
        digit = temp % 10
        s += digit
        temp //= 10

    if s == 10:
        print(i)

