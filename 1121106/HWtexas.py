def compare(arr):
    face={'S':4,'H':3,'D':2,'C':1}
    num={'A':1,'2':2,'3':3,'4':4,'5':5,'6':6,'7':7,'8':8,'9':9,'10':10,'J':11,'Q':12,'K':13}
    for i in range(6):
        if((len(arr[i])==2)and((arr[i][0]not in face)or(arr[i][1]not in num)))or((len(arr[i])>2)and((arr[i][0]not in face)or(arr[i][1::]!='10')))or(len(arr[i])<2):
            print('Error input')
            return
    if(x==1):
        print('Duplicate deal')
        return
    color=[0 for i in range(4)]
    number=[0 for i in range(13)]
    for j in range(6):
        color[face[arr[j][0]]-1]+=1
    for k in range(6):
        number[num[arr[k][1::]]-1]+=1
    s=''
    for m in range(13):
        s+=str(number[m])
    s1=s.split('0')
    y=0
    for n in range(len(s1)):
        if(len(s1[n])>=5):
            y=1
    if (len(s1[0]+s1[-1])>=5):
        y=1
    z=0
    Z=[]
    if ((y==1)and(max(color)>=5)):
        for i in range(len(arr)):
            if(color.index(max(color))==(face[arr[i][0]]-1)):
                Z.append(num[arr[i][1::]])
        Z.sort()
        z1=[0 for x in range(13)]
        for j in range(len(Z)):
            z1[Z[j]-1]+=1
        z2=''
        for k in range(13):
            z2+=str(z1[k])
        z3=z2.split('0')
        if (('11111'in z3)or(z3[0]+z3[-1]=='11111')):
            z=1
    if (z==1)and(y==1):return 9
    elif(4 in number):return 8
    elif((3 in number)and(2 in number))or((max(number)>=3)and(number.count(max(number))>=2)):return 7
    elif(max(color)>=5):return 6
    elif(y==1):return 5
    elif(3 in number):return 4
    elif(number.count(2)>=2):return 3
    elif(number.count(2)==1):return 2
    else:return 1

a1=input()
b1=input()
c1=input()
a2=a1.split(' ')
b2=b1.split(' ')
c2=c1.split(' ')
al=a2+b2+c2
x=0
for i in range(len(al)):
    for j in range(i+1,len(al)):
        if al[i]==al[j]:
            x=1
a=compare(a2+c2)
if (a!=None):
    b=compare(b2+c2)
    if(b!=None):
        if(a>b):
            print('A %d'%a)
        elif(b>a):
            print('B %d'%b)
        elif(a==b):
            print('Tie')