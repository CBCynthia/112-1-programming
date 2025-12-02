a=int(input())
A=[input().split(' ') for i in range(a)]
b= input().split(' ')
B=[input().split('+') for j in range(int(b[1]))]
for k in B:
    if(int(b[1])==1):
        k=k.split(' ')
    else:
        for m in k:
            m=m.split(' ')