def find(dic,s,e,arr):
    if(arr.count(s)>1):
        print('s',s)
        return s
    if (e in dic[s]):
        print('e',e)

        return e
    else:
        b=''
        print('s',s)
        for i in dic[s]:
            print('i',i)
            arr.append(i)
            print('arr',arr)
            b=i+' '+find(dic,i,e,arr)
            if(len(arr)>0):arr.pop(-1)
            if(b[-1]==','):
                continue
            else:b+=','
            print('b',b)
        return b

def main():
    a=input()
    a1=a.split(' ')
    s=a1[1]
    e=a1[2]
    b=input()
    b1=set(b)
    A={}
    for i in range(int(a1[0])):
        c=input()
        c1=c.split(' ')
        for j in range(2):
            if (c1[j]not in A):
               A[c1[j]]=set()
            if j==0:
                A[c1[j]].add(c1[1])
            else:
                A[c1[j]].add(c1[0])
    print('A',A)
    cc=A[s]&b1
    print('cc',cc)
    print('------------------------')
    f=''
    B=set()
    if(len(cc)==1):
        f=find(A,s,cc,[])
        B.add(f)
    else:
        for k in range(len(cc)):
            for m in cc:
                b11=find(A,s,m,[])
                print('B',B)
                B.add(b11)
    print('------------------------')
    B1=list(B)
    print('B1',B1)
    for i1 in range(len(B1)):
        print('-------')
        print('i1',i1,'\ni1-1',B1[i1][-1])
        f1=find(A,B1[i1][-1],e,[])
        print('f1',f1)
        if (f1[-1]=='a'):
            continue
        else:B1[i1]+=' '+f1
        print('B12',B1)
    x=B1[1]
    for ii in range(len(B1)):
        if len(x)>len(B1[ii]):
            x=B1[ii]
    y=s+' '+x
    print('y',y)

    
main()