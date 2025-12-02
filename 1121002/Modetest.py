A=[18.00,19.00,20.00,18.00,19.00,21.00]
a=6
A.sort()
print(A)
x=[1]
y=0
for i in range(1,a):
    if(A[i]==A[i-1]):
        z=x[y]+1
        x[y]=z
        print('%dand%d,same'%(i-1,i))
    else:
        z=1
        y+=1
        x.append(z)
        print('%dand%d,different'%(i-1,i))
print(x)
for ii in range(1,len(A)):
    print(ii)
    print("A:%d"%len(A))
    if(A[ii]==A[ii-1]):
        del A[ii]
        print('del')
        print('A=',A)
    else:
        print("different")
        print('different %d %d'%(ii,len(A)))
        ii=-1
print(A)