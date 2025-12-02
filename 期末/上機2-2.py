a=int(input())
A=[]
for i in range(a):A.append(input().split(' '))
b=list(map(lambda x:(int(x[1])+int(x[2])+int(x[3])+int(x[4]))/4,A))
for j in range(len(b)):A[j]=[A[j][0],int(b[j])]
b1=list(filter(lambda x:x[1]>=60,A))
b1=sorted(b1,key=lambda x:x[1])
for k,m in b1:print(k,m)