def is_palindrome(s):
    if s=="":
        return ""
    else:
        return s[-1]+is_palindrome(s[:-1])
str=input("enter string:")
if str==is_palindrome(str):
    print("yes")
else:
    print("no")
