income=int(input("enter income:"))
if income>=0 and income<=250000:
    print("no tax")
elif income>=250001 and income<500000:
    print("tax is",income*0.05)
elif income>=500001 and income<1000000:
    print("tax is",income*0.2)
else:
    print("tax is",income*0.3)
