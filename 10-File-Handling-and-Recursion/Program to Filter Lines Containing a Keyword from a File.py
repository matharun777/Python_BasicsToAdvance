f1=open("chatlog.txt","r")
f2=open("new.txt","w")
f3=f1.readlines()
for i in f3:
    if 'urgent' in i:
        f2.writelines(i)
f1.close()
f2.close()

