a1=int(input())
if a1!=10:#如果沒全倒就再丟一球
    a2=int(input())
else:
    a2=0
b1=int(input())
if b1==10:#如果全倒就再丟兩球
    b11=int(input())
    if b11!=10:
        b12=int(input())
else:
    b2=int(input())
    if b1+b2==10:
        b21=int(input())

if (a1+a2==10)and(a1!=10):
    ascore=a1+a2+b1
elif(a1==10):
    if(b1==10):
        ascore=a1+b1
    elif(b1!=10):
        ascore=a1+b1+b2
else:
    ascore=a1+a2
    
if (b1==10):
    bscore=b1+b11+b12
elif (b1+b2==10):
    bscore=b1+b2+b21
else:
    bscore=b1+b2
sum=ascore+bscore
print("%d"%sum)