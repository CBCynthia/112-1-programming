def F(x,y,a,b):
    if x<0:
        x=0
        print("%s Win"%b)
    elif (x>=0) and ((y>=0) and (x<y)) or (y<0):
        print("%s Win"%a)
    elif (x>=0) and (y>=0) and (x>y):
        print("%s Win"%b)
    elif (x>=0) and (y>=0) and (x==y):
        print("Tie")

def S(x,y,a,b):
    if ((x<0)and(y<0)) or ((x>=0)and(y>=0)and(x==y)):
        print("Tie")
    elif (y<0) or ((x>=0)and(y>=0)and(x<y)):
        print("%s Win"%a)
    elif (x<0) or ((x>=0)and(y>=0)and(x>y)):
        print("%s Win"%b)

a=input()
a1=input()
a2=input()
a3=input()
b=input()
b1=input()
b2=input()
b3=input()
point={'A':0.5,'2':2,"3":3,"4":4,"5":5,"6":6,"7":7,"8":8,"9":9,"10":10,"J":0.5,"Q":0.5,"K":0.5}
asum=point[a1]+point[a2]+point[a3]
bsum=point[b1]+point[b2]+point[b3]
ad=10.5-asum
bd=10.5-bsum
F(ad,bd,a,b)
S(ad,bd,a,b)