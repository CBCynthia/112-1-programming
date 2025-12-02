import numpy
a=int(input())
L=[]
for i in range(a):
    adr=input()
    adr1=adr.split()
    adr2=list(numpy.int_(adr1))
    L.insert(i,adr2)
for j in range(a):
    for i in range(1,a):
        if(L[i][0]<L[i-1][0]):
            temp=L[i]
            L[i]=L[i-1]
            L[i-1]=temp
#print(L)
s=L[0][0]
e=L[0][1]
sum=0
for j in range(a):
    if(j!=a-1)and(e>=L[j+1][0]): #連
        if(e<L[j+1][1]):
            e=L[j+1][1]
            #print('1')
        if(s>L[j+1][0]):
            s=L[j+1][0]
            #print('1-1')
    elif(j!=a-1)and(e<L[j+1][0]): #斷
        sum+=e-s
        s=L[j+1][0]
        e=L[j+1][1]
        #print('2')
    elif(j==a-1):
        if(e<L[j][1]):
            e=L[j][1]
            #print('3')
        if(s>L[j][0]):
            s=L[j][0]
            #print('3-1')
        sum+=e-s
        #print('4')
print(sum)