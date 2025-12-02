def square (arr,num):
    a=[]
    b=[]
    for i in range ((num**2)):
        if(i==0)or(i%num!=0):
            a.append(arr[i])
        else:
            b.append(a)
            a=[]
            a.append(arr[i])
        if(i==(num**2)-1):
            b.append(a)
    return b

def tran(arr,com):
    for i in range(len(arr)):
        if (arr[i] in com):arr[i]=1
        else:arr[i]=0
    return arr

def check(arr,num):
    return arr.count(1)==num
    
a=int(input())
b=int(input())
a1=input().split()
a2=input().split()
b1=input().split()
a1=square(a1,a)
a2=square(a2,a)

c1,c2=0,0
for i in range(a):
    a1[i]=tran(a1[i],b1)
    a2[i]=tran(a2[i],b1)
for h in range(a):
    if(check(a1[h],a)):
        c1+=1
    if(check(a2[h],a)):
        c2+=1
    
a10,a20=[],[]
for x in range(a):
    z1,z2=[],[]
    for y in range(a):
        z1.append(a1[y][x])
        z2.append(a2[y][x])
    a10.append(z1)
    a20.append(z2)
for v in range(a):
    if(check(a10[v],a)):
        c1+=1
    if(check(a20[v],a)):
        c2+=1
    
a11,a21=0,0
for j in range(a):
    if a1[j][j]==1:a11+=1
    if a2[j][j]==1:a21+=1
if(a11==a):
    c1+=1
if(a21==a):
    c2+=1

a12,a22=0,0
for k in range(a):
    if a1[a-1-k][k]==1:a12+=1
    if a2[a-1-k][k]==1:a22+=1
if(a12==a):
    c1+=1
if(a22==a):
    c2+=1

if(c1>c2):print('A Win')
elif(c2>c1):print('B Win')
else:print('Tie')