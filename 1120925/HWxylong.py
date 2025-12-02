a1=int(input())
a2=int(input())
b1=int(input())
b2=int(input())
c1=int(input())
c2=int(input())
if (a2<b1)and(b2<c1):#全斷
    sum=abs(c2-c1)+abs(b2-b1)+abs(a2-a1)
    #print('a')
elif (a2>=b1)and((b2>=c1) or (a2>=c1)):#全連
    M=max(a2,b2,c2)
    sum=abs(M-a1)
    #print('b')
elif (a2>=b1) and ((a2<c1) or (b2<c1)): #ab c
    M=max(a2,b2)
    sum=abs(M-a1)+abs(c2-c1)
    #print('c')
elif (a2<b1) and (b2>=c1): #a bc
    M=(b2,c2)
    sum=abs(a2-a1)+abs(M-b1)
    #print('d')
print(sum)