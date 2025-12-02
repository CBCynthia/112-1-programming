a=int(input())
A=[]
for i in range(a):
    b=A.append(input().split(' '))
m70=list(filter(lambda x:int(x[1])>=70,A))
m8=list(map(lambda x:int(x[1])*0.8,m70))
B=[]
for j in range(len(m8)):
    B.append([m70[j][0],m8[j]])
b=sorted(B,key=lambda x:x[1],reverse=True)
for k,m in b:
    print(k,int(m))