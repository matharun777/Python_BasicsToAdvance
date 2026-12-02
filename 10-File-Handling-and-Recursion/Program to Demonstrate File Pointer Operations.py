f1=open("example.txt","r")
f2=f1.read(4)
print(f2.tell())
f2.seek(0)
