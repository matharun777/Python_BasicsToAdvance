while True:
    print("==ATM==")
    print("1.Deposit")
    print("2.Withdraw")
    print("3.Exit")
    amt=1000
    ch=int(input("choice"))
    if ch==1:
        damt=int(input("deposit"))
        amt+=damt
    elif ch==2:
        wamt=int(input("withdraw"))
        amt-=wamt
    else:
        print(amt)
        break
    
