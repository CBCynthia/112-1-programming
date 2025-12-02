a=input()
b=input().split(' ')
c=input()
s=c.find(a)
B=[]
for i in b:
    b1=c.find(i,s+len(a))
    B.append(b1)
dna=[]
while(s!=-1)and(B.count(-1)!=len(B)):
    e=max(B)
    for j in B:
       if(j<e)and(j!=-1):
           e=j
    d=c[s+len(a):e]
    dna.append(d)
    s=c.find(a,e)
    B=[]
    for i in b:
        b1=c.find(i,s+len(a))
        B.append(b1)
if (len(dna)==0):
    print('No gene')
else:
    d1=sorted(dna)
    d2=sorted(d1,key=lambda x:len(x))
    for k in d2:
        print(k)