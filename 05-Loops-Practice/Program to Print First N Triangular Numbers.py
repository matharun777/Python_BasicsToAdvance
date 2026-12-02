n = int(input("Enter value of n: "))

print("First", n, "triangular numbers:")

for k in range(1, n + 1):
    triangular = k * (k + 1) // 2
    print(triangular, end=" ")
