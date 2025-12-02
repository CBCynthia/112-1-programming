def find(dic:dict, start, end, ar=[], arr=[]):
    ar.append(start)
    print('start',start)
    if(ar.count(start)>1)or(end in ar):
        print('???')
        print('start2',start)
        print('ar1',ar)
        return
    if (end in dic[start])and(ar.count(end)<1):
        ar.append(end)
        arr+=ar
        ar.pop(-1)
        print('arr',arr)
        print('??')
        return arr
    else:
        for i in dic[start]:
            print('start1',start)
            print('i',i)
            print('ar',ar)
            if( i not in ar):
                find( dic, i, end, ar,arr)
        print('?')
        ar.pop(-1)
        print('ar2',ar)
        return arr
def check(arr,end):
    a=0
    #print('end',end,'arr',arr)
    for i in arr:
        if(end not in i):
            a+=1
            #print('aa',a)
    #print('a',a==len(arr))
    return a==len(arr)

def main():
    a=input().split(' ')
    s=a[1]
    e=a[2]
    b=input().split(' ')
    b1=set(b)
    A={}
    for i in range(int(a[0])):
        c=input().split(' ')
        for j in range(2):
            if (c[j]not in A):
               A[c[j]]=set()
            if j==0:
                A[c[j]].add(c[1])
            else:
                A[c[j]].add(c[0])
    #print('A',A)
    dis=[]
    for k in b:
        d=find(A,s,k,[],[])
        if(d==None)or(d==[]):continue
        else:dis.append(d)
    print('dis49',dis)
    dis.sort()
    if(len(dis)>1):
        for q in range(1,len(dis)):
            if(dis[q]==dis[q-1]):
                del dis[q]
    #print('dis55',dis)
    
    
    ff=0
    dn=[]
    for i in range(len(dis)):
        print('dis[',i,'][-1]',dis[i][-1],'e',e)
        dd=dis[i][-1]
        d1=find(A,dd,e,[],[])
        print('d1',d1)
        if(d1!=[]):
            dn.append(d1)
        #print('dn',dn)
        if(dn!=None)and(d1!=[]):
            d2=sorted(dn,key=lambda x:len(x))
            for j in d2:
                dis[i]=dis[i]+d2[0][1::]
                #print('dis64',dis)
        dn=[]
    print('dis74',dis,len(dis))
    
    
    if(ff==len(dis))or(check(dis,e)):
        print('NO')
    else:
        dise=sorted(dis,key=lambda x:len(x))
        near=set(dise[0])
        bs=near&b1
        for j in bs:
            print(j,end=' ')
        print()
        for k in dise[0]:
            print(k,end=' ')
        print()

main()