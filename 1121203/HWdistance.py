import math
def main():
    a=int(input())
    A=[]
    for i in range(a):
        b=input()
        b1=b.split(' ')
        A.append(b1)
    B=[]
    for j in range(a-1):
        for k in range(j+1,a):
            dis=math.sqrt(math.pow(int(A[j][1])-int(A[k][1]),2)+math.pow(int(A[j][2])-int(A[k][2]),2)+math.pow(int(A[j][3])-int(A[k][3]),2))
            B.append([dis,j,k])
    B.sort()
    #print(B)
    for m in range(3):
        a1=B[m][1]
        a2=B[m][2]
        print('%d %d %s %s %s %s %s %s'%(a1+1,a2+1,A[a1][1],A[a1][2],A[a1][3],A[a2][1],A[a2][2],A[a2][3]))
        
main()