a=int(input())
b=int(input())
c=int(input())
d=int(input())
e=int(input())
l=int(input())
f=(a*0.08)+(b*0.139)+(c*0.135)+(d*1.128)+(e*1.483)
g=(a*0.07)+(b*0.130)+(c*0.121)+(d*1.128)+(e*1.483)
h=(a*0.06)+(b*0.108)+(c*0.101)+(d*1.128)+(e*1.483)
m=(a*0.05)+(b*0.100)+(c*0.090)+(d*1.128)+(e*1.483)

"""if l==2:
    f+=250
    g+=250
    h+=250
if l==3:
    f+=200
    g+=200
    h+=200
if l==5:
    f+=150
    g+=150
    h+=150
if l==7:
    f+=0
    g+=0
    h+=0"""
    
i=abs(183-f)
i1=183-f
j=abs(383-g)
j1=383-g
k=abs(983-h)
k1=983-h
n=abs(1283-m)
n1=1283-m

if (i1<0 and j1>0) or (i<j and i<k and i<n):
    if f<=183:
        print('183')
    else:
        print('%d'%f)
    print('183')
elif (j1<0 and k1>0) or (j<i and j<k and j<n):
    if g<=383:
        print('383')
    else:
        print('%d'%g)
    print('383')
elif (k1<0 and n1>0) or (k<i and k<j and k<n):
    if g<=983:
        print('983')
    else:
        print('%d'%k)
    print('983')
else :
    if n<=1283:
        print('1283')
    else:
        print('%d'%n)
    print('1283')