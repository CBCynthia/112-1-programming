import functools as f
a=int(input())
A=[]
for i in range(a):A.append(input().split(' '))
b=int(input())
s=f.reduce(lambda x,y:x+y,list(map(lambda x:int(x[0])*float(x[1]),A)))
n=(1-(b/30))+(s*0.001)
print('%d'%(int(n*100))+'%')