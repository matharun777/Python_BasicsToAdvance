def bill(amt,tax=5,dis=0):
    fb=amt+amt*(tax/100)-amt*(dis/100)
    return fb
print(bill(1000,50,100))
print(bill(amt=10000,dis=100,tax=200))
