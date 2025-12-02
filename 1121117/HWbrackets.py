def check(string,d):
    l={'{':1,'[':2,'(':3}
    r={'}':1,']':2,')':3}
    a=0
    B=[]
    c=''
    for i in range(len(string)):
        if (string[i] in l):
            B.append(l[string[i]])
            a+=1
        elif (a==d)and(string[i] not in r):
            c+=string[i]
        if (string[i] in r):
            if(len(B)==0):
                return 'fail',None
            if(r[string[i]]==B[-1]):
                B.pop(-1)
                a-=1
            else:
                return 'fail',None
        #print(B)
        if(i==len(string)-1)and(len(B)!=0):
            return 'fail',None
    if (len(c)==0):
        return 'pass','EMPTY'
    else:
        return 'pass',c
    

def main():
    A=[]
    n=int(input())
    d=int(input())
    for i in range(n):
        a=input()
        A.append(a)
    R=[]
    for j in range(n):
        result,sen=check(A[j],d)
        R.append([result,sen])
    for k in range(n):
        if(R[k][1]==None):
            print(R[k][0])
        else:
            print('%s, %s'%(R[k][0],R[k][1]))
main()