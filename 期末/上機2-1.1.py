a=int(input())
A=[]
for i in range(a):A.append(input().split(' '))
b=list(filter(lambda x:int(x[1])>=70,A))
b1=list(map(lambda x:int(x[1])*0.8,b))
for j in range(len(b)):b[j][1]=int(b[j])
b=sorted(b,key=lambda x:x[1],reverse=True)
for k,m in b:print(k,m)