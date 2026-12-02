f1=open("file.txt","r")
f2=f1.readlines()
for i in f2[::-1]:
    print(i)
