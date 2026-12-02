f1=open("log.txt","r")
f2=readlines()
for i in f2:
    if i.strip().endswith("AM"):
        print(i.strip())
f1.close()
