def d0(dic,arr):
    for j in arr:
        A=[]
        for i in dic:
            a=dic[i]
            for k in j:
                if(len(a&k)==len(k)):
                    if (i in A):continue
                    else:A.append(i)
        for m in A:
            print(m,end=' ')
        print()
    
def d1(dic,arr):
    for j in arr:
        A={}
        for i in dic:
            a=dic[i]
            for k in j:
                if(len(a&k)>0):
                    if(i not in A):
                        A[i]=len(a&k)
                    else:
                        z=A[i]
                        A[i]=z+len(a&k)
        n=max(A.values())
        for k,v in A.items():
            if(v==n):
                print(k,end=' ')
        print()

def main():
    A={}
    a=int(input())
    for i in range(a):
        b=input()
        b1=b.split(' ')
        A[b1[0]]=set(b1[1:])
    c=int(input())
    B=[]
    for j in range(c):
        c1=input().split('+')
        D=[]
        for k in c1:
            c2=k.split(' ')
            c3=set(c2)
            if ('' in c3):
                c3.remove('')
            D.append(c3)
        B.append(D)
    d=int(input())
    if (d==0):d0(A,B)
    else:d1(A,B)
       
main()