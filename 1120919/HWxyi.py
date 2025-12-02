import math
a=float(input())
b=float(input())
c=float(input())
d=(b**2)-(4*a*c)
e=(-b)/(2*a)
if e==(-0):
    e*=-1
if d>=0 :
    ans=math.sqrt(d)
    ans/=(2*a)
    '''aa=e+ans
    ab=e-ans'''
    print("%.1f"%(e+ans))
    print("%.1f"%(e-ans))
else:
    ans=math.sqrt((-1)*d)
    ans/=(2*a)
    print("%.1f+%.1fi"%(e,ans))
    print("%.1f-%.1fi"%(e,ans))