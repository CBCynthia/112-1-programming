import math
a=input()
b=input()
c=input()
A=a.split(',')
B=b.split(',')
C=c.split(',')
A[0]=int(A[0])
B[0]=int(B[0])
C[0]=int(C[0])
for i in range(1,4,1):
    A[i]=int(A[i])/100
    B[i]=int(B[i])/100
    C[i]=int(C[i])/100

if (A[0]<11) and (A[0]>0) :
    asum=380*A[0]
elif (A[0]<21) and (A[0]>10):
    asum=math.ceil(380*A[1]*A[0])
elif (A[0]<31) and (A[0]>20):
    asum=math.ceil(380*A[2]*A[0])
elif (A[0]>30):
    asum=math.ceil(380*A[3]*A[0])

if (B[0]<11) and (B[0]>0) :
    bsum=1200*B[0]
elif (B[0]<21) and (B[0]>10):
    bsum=math.ceil(1200*B[1]*B[0])
elif (B[0]<31) and (B[0]>20):
    bsum=math.ceil(1200*B[2]*B[0])
elif (B[0]>30):
    bsum=math.ceil(1200*B[3]*B[0])
    
if (C[0]<11) and (C[0]>0) :
    csum=180*C[0]
elif (C[0]<21) and (C[0]>10):
    csum=math.ceil(180*C[1]*C[0])
elif (C[0]<31) and (C[0]>20):
    csum=math.ceil(180*C[2]*C[0])
elif (C[0]>30):
    csum=math.ceil(180*C[3]*C[0])
   
m=max(asum,bsum,csum)
if (m==asum):
    print("A,%d"%asum)
    if bsum>=csum:
        print("B,%d"%bsum)
        print("C,%d"%csum)
    else:
        print("C,%d"%csum)
        print("B,%d"%bsum)
elif (m==bsum):
    print("B,%d"%bsum)
    if asum>=csum:
        print("A,%d"%asum)
        print("C,%d"%csum)
    else:
        print("C,%d"%csum)
        print("A,%d"%asum)
elif (m==csum):
    print("C,%d"%csum)
    if asum>=bsum:
        print("A,%d"%asum)
        print("B,%d"%bsum)
    else:
        print("B,%d"%bsum)
        print("A,%d"%asum)
sum=asum+bsum+csum
print(sum)