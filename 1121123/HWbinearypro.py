import math

def bine(x):
    if(len(x)==1):
        return int(x)
    else:
        return int(x[0])*math.pow(2, len(x)-1)+bine(x[1::])
    
def coun(y,t):
    if (y==0)or(y==1):
        return t
    elif(y%2==0):
        return coun(y/2,t+1)
    else:
        return coun((y+1)/2,t+1)
    
def enib(z):
    if (z==0)or(z==1):
        return str(z)
    else:
        return str(z%2)+enib(z//2)
    
def main():
    A=[]
    a=0
    while(a!='-1'):
        a=input()
        if(a!='0')and(a!='-1'):
            A.append(a)
    A1=[]
    a2=0
    for i in range(len(A)):
        a1=int(bine(A[i]))
        for k in range(a1+1):
            a2+=coun(k,0)
        A1.append(a2)
        a2=0
    for j in range(len(A1)):
        e=enib(A1[j])
        if len(e)!=14:
            e+='0'*(14-len(e))
        print(e[::-1])

main()