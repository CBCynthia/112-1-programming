import math
a=float(input())
b=float(input())
BMI=math.floor((b/(a**2))*1000)/1000
if (BMI*1000%10)==5 and (BMI*100%10)%2>=1.0:
    ans=math.floor(BMI*100)/100+0.01
    print("%.2f"%ans)
elif (BMI*1000%10)==5 and (BMI*100%10)%2<1.0:
    BMI=math.floor((BMI*100))/100
    print("%.2f"%BMI)
else:
    ans=round(BMI,2)
    print("%.2f"%ans)