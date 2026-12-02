print("3-digit Armstrong numbers:")

for num in range(100, 1000):
    temp = num
    sum = 0

    while temp > 0:
        digit = temp % 10
        sum += digit ** 3
        temp //= 10

    if sum == num:
        print(num)
