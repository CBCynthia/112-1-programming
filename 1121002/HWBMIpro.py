import math
import numpy
a=int(input())
A=[]
for i in range(a):
    info=input()
    info1=info.split()
    info2=list(numpy.float_(info1))
    A.append(info2)
#print(A)
BMI=[]
for j in range(a):
    bmi=math.floor((A[j][1]/(A[j][0]**2))*1000)/1000
    if (bmi*1000%10)==5 and (bmi*100%10)%2>=1.0:
        ans=math.floor(bmi*100)/100+0.01
        BMI.append(ans)
    elif (bmi*1000%10)==5 and (bmi*100%10)%2<1.0:
        ans=math.floor((bmi*100))/100
        BMI.append(ans)
    else:
        ans=round(bmi,2)
        BMI.append(ans)
#print(BMI)
BMI.sort()
print(format(BMI[a-1],'0.2f'))
print(format(BMI[0],'0.2f'))
if a%2==1:
    b=a//2
    print(format(BMI[b],'0.2f'))
else:
    b=a//2
    mid=(BMI[b]+BMI[b-1])/2
    
    bmi=math.floor((mid)*1000)/1000
    if (bmi*1000%10)==5 and (bmi*100%10)%2>=1.0:
        mid =math.floor(bmi*100)/100+0.01
    elif (bmi*1000%10)==5 and (bmi*100%10)%2<1.0:
        mid=math.floor((bmi*100))/100
    else:
        mid=round(bmi,2)
    
    print(format(mid,'0.2f'))
y=0
B=sorted(BMI)
#print(B)
for i in B:
    if y<B.count(i):
        x=i
        y=B.count(i)
print(x)