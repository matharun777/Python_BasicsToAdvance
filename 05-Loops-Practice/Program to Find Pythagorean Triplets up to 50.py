print("Pythagorean Triplets with c ≤ 50:")

for c in range(1, 51):
    for a in range(1, c):
        for b in range(a, c):
            if a*a + b*b == c*c:
                print(a, b, c)
