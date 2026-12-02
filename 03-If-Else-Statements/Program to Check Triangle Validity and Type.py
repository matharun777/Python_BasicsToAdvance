s1=int(input("enter length of side1:"))
s2=int(input("enter length of side2:"))
s3=int(input("enter length of side3:"))
if s1+s2>s3 or s1+s3>s2 or s2+s3>s1:
    print("yes,triangle")
else:
    print("no")

if s1==s2==s3:
    print("equilateral")
elif s1==s2 or s1==s3 or s2==s3:
    print("isoceles")
else:
    print("scalene")
