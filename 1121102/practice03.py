def A(aa):
    for i in range(aa):
        for j in range(aa):
            print('%3d'%((aa-i)+(aa*j)),end='')
        print()
def B(bb):
    for i in range(bb):
        for j in range(bb):
            print('%3d'%((bb**2-(bb-1-i))-bb*j),end='')
        print()
def C(cc):
    for i in range(cc):
        for j in range(cc):
            print('%3d'%((cc**2-(cc-j-1))-(cc*i)),end='')
        print()
def D(dd):
    for i in range(dd):
        for j in range(dd):
            print('%3d'%((dd*(i+1))-j),end='')
        print()
a=int(input())
b=int(input())
if(b==1):
    A(a)
elif (b==2):
    B(a)
elif (b==3):
    C(a)
elif(b==4):
    D(a)