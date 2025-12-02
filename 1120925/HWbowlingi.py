a1=int(input())
if a1!=10:#如果沒全倒就再丟一球
    a2=int(input())
else:
    a2=0
b1=int(input())
if b1!=10:
    b2=int(input())
    b11=0
    b12=0
elif (b1==10):
    b2=0
if (b1+b2==10):
    b11=int(input())
    if b1!=10:
        b12=0
    elif (b1==10):
        b12=int(input())
sum=0
    
if (a1+a2<10):
    sum+=a1+a2
    #print('a')
elif(a1+a2==10) and (a1!=10):
    sum+=a1+a2+b1
    #print('b')
elif(a1==10):
    sum+=a1+b1+b2
    if b2==0:
        sum+=b11
    #print('c')
    
#print(sum,"a1=%d, b1=%d, b2=%d, b11=%d"%(a1,b1,b2,b11))
sum+=b1+b2+b11+b12
print(sum)