a=int(input())
b=int(input())
c=int(input())
if (a<=0 or b<=0 or c<=0) or (a+b<=c or c+b<=a or a+c<=b) :
    print("not a triangle")
elif a==b and b==c and a==c :
    print("equilateral triangle")
elif (a==b and b!=c) or (c==b and b!=a) or (a==c and a!=b) :
    print("isosceles triangle")
elif (a**2>b**2+c**2) or (b**2>a**2+c**2) or (c**2>b**2+a**2) :
   print("obtuse triangle") 
elif (a**2==b**2+c**2) or (b**2==a**2+c**2) or (c**2==b**2+a**2) :
   print("right triangle") 
elif (a**2<b**2+c**2) or (b**2<a**2+c**2) or (c**2<b**2+a**2) :
   print("acute triangle") 
else:
    print("triangle")