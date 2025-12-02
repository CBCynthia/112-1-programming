def A(aa):
    for k in range(aa):
        for i in range(k+1):
            print(i+1,end='')
        for j in range(aa-k-1,0,-1):
            
            print('#',end='')
        print()
def B(bb):
    for k in range(bb):
        for i in range(2*(bb-1-k)):
            print('#',end='')
        for j in range(k+1):
            print(j+1,end='')
        for m in range(k,0,-1):
            print(m,end='')
        print()
def C(cc):
    for i in range(cc):
        for j in range(i+1):
            print(j+1,end='')
        for k in range(cc-i-1):
            print('^',end='')
        print()
    for ii in range(cc):
        for jj in range(cc-ii,0,-1):
            print(jj,end='')
        for kk in range(ii):
            print('^',end='')
        print()
def D(dd):
    for i in range(dd):
        for j in range(dd-1-i):
            print('^',end='')
        for m in range(i,0,-1):
            print(m+1,end='')
        for k in range(i+1):
            print(k+1,end='')
        for jj in range(dd-1-i):
            print('^',end='')
        print()
    for ii in range(dd-1):
        for j in range(ii+1):
            print('^',end='')
        for m in range(dd-1-ii,0,-1):
            print(m,end='')
        for k in range(dd-ii-2):
            print(k+2,end='')
        for jj in range(ii+1):
            print('^',end='')
        print()

a=int(input())
b=int(input())
if (a==1):
    A(b)
elif(a==2):
    B(b)
elif(a==3):
    C(b)
elif(a==4):
    D(b)