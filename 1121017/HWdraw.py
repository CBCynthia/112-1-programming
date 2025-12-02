def C1(n): #正三角形
    for i in range(n):
        print((n-i-1)*'#'+(i+1)*'*'+i*'*'+(n-i-1)*'#')
    
def C2(n): #倒三角形
    for i in range(n):
        print(i*'#'+(n-i)*'*'+(n-i-1)*'*'+i*'#')
    
def C3(n): #菱形
    n//=2
    for i in range(n+1):
        print(' '*(n-i)+'*'*(i+1)+'*'*i)
    for j in range(n):
        print(' '*(j+1)+'*'*(n-j)+'*'*(n-j-1))
    
def C4(n): #魚形
    n//=2
    for i in range(n+1):
        print(' '*(n-i)+'*'*(i+1)+'*'*i+(n-i)*' '+(n-i)*' '+'-'*i)
    for j in range(n):
        print(' '*(j+1)+'*'*(n-j)+'*'*(n-j-1)+(j+1)*' '+(j+1)*' '+'-'*(n-j-1))
    
c=int(input())
n=int(input())
if (n%2==0)or((n<=2)or(n>=50)):
    print('error')
elif(n%2==1)and((n>=3)or(n<=49)):
    if (c==1):
        C1(n)
    elif (c==2):
        C2(n)
    elif (c==3):
        C3(n)
    elif (c==4):
        C4(n)
