import numpy
import math

def H(a,b,c):
    s=(a+b+c)/2
    A=math.sqrt(s*(s-a)*(s-b)*(s-c))
    A=round(A,2)
    return A

T=[]
a=int(input())
for i in range(a):
    b=input()
    c=b.split()
    d=list(numpy.int_(c))
    T.insert(i,d)
    
A=[]
for j in range(a):
    if (T[j][0]<=0 or T[j][1]<=0 or T[j][2]<=0) or (T[j][0]+T[j][1]<=T[j][2] or T[j][2]+T[j][1]<=T[j][0] or T[j][0]+T[j][2]<=T[j][1]) :
        A.insert(j,["not a triangle",0])
    elif T[j][0]==T[j][1] and T[j][1]==T[j][2] and T[j][0]==T[j][2] :
        area=H(T[j][0],T[j][1],T[j][2])
        A.insert(j,["equilateral triangle",area])
    elif (T[j][0]==T[j][1] and T[j][1]!=T[j][2]) or (T[j][2]==T[j][1] and T[j][1]!=T[j][0]) or (T[j][0]==T[j][2] and T[j][0]!=T[j][1]) :
        area=H(T[j][0],T[j][1],T[j][2])
        A.insert(j,["isosceles triangle",area])
    elif (T[j][0]**2>T[j][1]**2+T[j][2]**2) or (T[j][1]**2>T[j][0]**2+T[j][2]**2) or (T[j][2]**2>T[j][1]**2+T[j][0]**2) :
        area=H(T[j][0],T[j][1],T[j][2])
        A.insert(j,["obtuse triangle",area])
    elif (T[j][0]**2==T[j][1]**2+T[j][2]**2) or (T[j][1]**2==T[j][0]**2+T[j][2]**2) or (T[j][2]**2==T[j][1]**2+T[j][0]**2) :
        area=H(T[j][0],T[j][1],T[j][2])
        A.insert(j,["right triangle",area])
    elif (T[j][0]**2<T[j][1]**2+T[j][2]**2) or (T[j][1]**2<T[j][0]**2+T[j][2]**2) or (T[j][2]**2<T[j][1]**2+T[j][0]**2) :
        area=H(T[j][0],T[j][1],T[j][2])
        A.insert(j,["acute triangle",area])
    else:
        area=H(T[j][0],T[j][1],T[j][2])
        A.insert(j,["triangle",area])
        
for kk in range(a):
    if (A[kk][0]!='not a triangle'):
        print("%s %.2f"%(A[kk][0],A[kk][1]))
    else:
        print("%s"%A[kk][0])
x=0
for ii in range(a):
    if (A[ii][0]=='not a triangle'):
        x+=1
#print(T)
#print(A)
if x==a:
    print("All inputs are not triangles!")
else:
    m=0
    M=0
    for k in range(a):
        if k==0:
            m=A[k][1]
            M=A[k][1]
        else:
            if (A[k][1]<m)and(A[k][1]>1):
                m=A[k][1]
            elif (A[k][1]>M):
                M=A[k][1]
    print('%.2f'%M)
    print('%.2f'%m)