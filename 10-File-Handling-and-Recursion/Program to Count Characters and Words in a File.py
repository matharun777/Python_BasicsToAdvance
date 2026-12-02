f1=open("story.txt","r")
f2=f1.read()
cc=0
for i in f2:
    cc+=1
f3=f2.split()
wc=0
for j in f3:
    wc+=1
print(cc,wc)
    
