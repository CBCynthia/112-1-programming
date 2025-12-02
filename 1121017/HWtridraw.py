def M1(n): #直角三角形
    for i in range(1,n+1):
        for j in range(i):
            print(j+1,end='')
        for k in range(j,0,-1):
            print(k,end='')
        print()
    
def M2(n): #正三角形
    for i in range(1,n+1):
        print('_'*(n-i),end='')
        for j in range(i):
            print(j+1,end='')
        for k in range(j,0,-1):
            print(k,end='')
        print('_'*(n-i),end='')
        print()
    
def M3(n): #倒三角形
    for i in range(n):
        print('_'*(i),end='')
        for j in range(n-i):
            print(j+1,end='')
        for k in range(j,0,-1):
            print(k,end='')
        print('_'*(i),end='')
        print()
        
m=int(input())
n=int(input())
if (m==1):
    M1(n)
elif (m==2):
    M2(n)
elif (m==3):
    M3(n)