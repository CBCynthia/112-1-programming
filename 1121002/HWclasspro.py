a=int(input())
C=[]
for i in range(a):
    c=input()
    time=int(input())
    C.insert(i,[c,time])
    for j in range(1,time+1):
        cc=input()
        C[i].insert(j+1,cc)
#print(C)
day=['1','2','3','4','5']
clas=['a','b','c','1','2','3','4','5','6','7','8','9']
x1=[]
for j in range(a): #j是不同堂課
    if (C[j][1]>3)or(C[j][1]<1):
        x1.append('1')
    for j1 in range(2,C[j][1]+2): #j1是不同時段
        if ((C[j][j1][0] in day)==False):
            x1.append('1')
        elif((C[j][j1][0] in day)==True):
            x1.append('0')
        if ((C[j][j1][1] in clas)==False):
            x1.append('1')
        elif((C[j][j1][1] in clas)==True):
            x1.append('0')
if (('1' in x1)==True):
    print('-1')
elif(('1' in x1)==False):
    y=0
    for k in range(a):
        for kk in range(k+1,a):
            ab= [q for q in C[k] for w in C[kk] if q==w]
            ab1=len(ab)
            if ab1!=0:
                for l in range(0,ab1):
                    if(type(ab[l])!=int):
                        print('%s,%s,%s'%(C[k][0],C[kk][0],ab[l]))
                        y=1
    if y==0:
        print("correct")