#18
'''#正三角
n=5
for i in range(n):
    print((n-i-1)*'#'+(i+1)*'*'+i*'*'+(n-i-1)*'#')'''
    
'''#菱形
n=7
n//=2
print(n)
for i in range(n+1):
    print(' '*(n-i)+'*'*(i+1)+'*'*i)
for j in range(n):
    print(' '*(j+1)+'*'*(n-j)+'*'*(n-j-1))'''
    
'''#fish
n=15
n//=2
print(n)
for i in range(n+1):
    print(' '*(n-i)+'*'*(i+1)+'*'*i+(n-i)*' '+(n-i)*' '+'-'*i)
for j in range(n):
    print(' '*(j+1)+'*'*(n-j)+'*'*(n-j-1)+(j+1)*' '+(j+1)*' '+'-'*(n-j-1))'''

#19  
'''#直角
n=5
for i in range(1,n+1):
    for j in range(i):
        print(j+1,end='')
    for k in range(j,0,-1):
        print(k,end='')
    print()'''

'''#正三角
n=4
for i in range(1,n+1):
    print('_'*(n-i),end='')
    for j in range(i):
        print(j+1,end='')
    for k in range(j,0,-1):
        print(k,end='')
    print('_'*(n-i),end='')
    print()'''
    
'''#倒三角
n=4
for i in range(n):
    print('_'*(i),end='')
    for j in range(n-i):
        print(j+1,end='')
    for k in range(j,0,-1):
        print(k,end='')
    print('_'*(i),end='')
    print()'''
    
#20
'''
n=4
a=0
print(a%4)
#0(1 2 3 4)
for i in range(1,n*n+1):
    print('%3d'%i,end='')
    if(i%n)==0:
        print()
#1(13 9 5 1)
for i in range(n*n-n+1,n*n+1):
    for j in range(n):
        print('%3d'%(i-j*n),end='')
    print()
#2(16 15 14 13)
for i in range(n*n,0,-1):
    print('%3d'%i,end='')
    if(i%n)==1:
        print()
#3(4 8 12 16)
for i in range(n,0,-1):
    for j in range(n):
        print('%3d'%(i+j*n),end='')
    print()
'''
a=10
print("%-3d"%a,end='')
print('a')