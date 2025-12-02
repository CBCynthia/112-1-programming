import math
def BMI(arr):
    h=int(arr[0])/100
    w=int(arr[1])*0.454
    if (h<0.5)or(h>2.5):
        print('Input Height Error')
        return
    if(w<20)or(w>300):
        print('Input Weight Error')
        return
    bmi=math.floor((w/(h**2))*100)/100
    if (bmi>24.00):
        print('BMI too high')
        return
    elif (bmi<18.50):
        print('BMI too low')
        return
    else:
        print('%.2f'%bmi)
        return
    

info=''
f=[]
while(info!='-1'):
    info=input()
    if info!='-1':
        a=info.split(' ')
        f.append(a)
for i in range(len(f)):
    BMI(f[i])