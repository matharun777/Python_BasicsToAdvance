f1=open("data.txt","r")
f2=f1.readlines()
count=0
for i in f2:
    count+=1
    print(count,"-",i)
    
    
