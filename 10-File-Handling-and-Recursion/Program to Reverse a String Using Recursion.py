def reverse_str(a):
    if a=="":
        return ""
    else:
        return a[-1]+reverse_str(a[:-1])
print(reverse_str("Tharun"))
