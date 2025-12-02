def D0():
    for i in range(1,n*n+1):
        print('%d '%i,end='')
        if(i%n)==0:
            print()
def D1():
    for i in range(n*n-n+1,n*n+1):
        for j in range(n):
            print('%d '%(i-j*n),end='')
        print()
def D2():
    for i in range(n*n,0,-1):
        print('%d '%i,end='')
        if(i%n)==1:
            print()
def D3():
    for i in range(n,0,-1):
        for j in range(n):
            print('%d '%(i+j*n),end='')
        print()

n=int(input())
s=input()
l=-(s.count("L"))
r=s.count("R")
d=(l+r)%4
if(d==0):
    D0()
elif(d==1):
    D1()
elif(d==2):
    D2()
elif(d==3):
    D3()