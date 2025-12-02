def check(ar):
    for i in ar:
        if(i!='A')and(i!='C')and(i!='G')and(i!='T'):
            print(ar)
            return 1
        else:return 0

a=input()
b=input().split(' ')
c=input()
p=0
p=check(a)
for n in b:
    p=check(n)
p=check(c)
if(p==0):
    s=c.find(a)
    A=[c.find(i,s+len(a)) for i in b]
    B=[]
    while(s!=-1)and(A.count(-1)!=len(A)):
        m=len(c)
        for j in A:
            if(j<m)and(j!=-1):m=j
        B.append(c[s+len(a):m])
        s=c.find(a,m+3)
        A=[c.find(i,s+len(a)) for i in b]
    if(B==[]):print('No gene')
    else:
        B=sorted(B)
        B=sorted(B,key=lambda x:len(x))
        for k in B:
            if(len(k)%2==1):print(k)
else:print('Input error')