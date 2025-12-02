import math

def G(n,k):
    if(n==1):
        return str(int(k))
    elif(k<math.pow(2,n-1)):
        return '0'+G(n-1,k)
    elif(k>=math.pow(2,n-1)):
        return '1'+G(n-1,math.pow(2,n)-1-k)
    
    
def main():
    A=[]
    a=0
    while(a!='-1'):
        a=input()
        if(a!='-1'):
            a1=a.split(' ')
            A.append(a1)
    for i in range(len(A)):
        print(G(int(A[i][0]),int(A[i][1])))
main()