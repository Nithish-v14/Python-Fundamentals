#while Loop
i=1
while i<=10:
    print(i)
    i+=1

#for Loop
for i in range(1,11):
    print(i)

#continue Statement
i=1
while i<=20:
    if(i%2==0):
        i+=1
        continue
    print(i)
    i+=1
#break Statement
i=1
while i<=10:
    if(i==5):
        break
    print(i)
    i+=1