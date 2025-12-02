a=int(input())
b=int(input())
c=int(input())

if (a<11) and (a>0) :
    a*=380
elif (a<21) and (a>10):
    a*=380*0.9
elif (a<31) and (a>20):
    a*=380*0.85
elif (a>30):
    a*=380*0.8
    
if (b<11) and (b>0) :
    b*=1200
elif (b<21) and (b>10):
    b*=1200*0.95
elif (b<31) and (b>20):
    b*=1200*0.85
elif (b>30):
    b*=1200*0.8
    
if (c<11) and (c>0) :
    c*=180
elif (c<21) and (c>10):
    c*=180*0.85
elif (c<31) and (c>20):
    c*=180*0.8
elif (c>30):
    c*=380*0.7

total=a+b+c
print("%d"%total)