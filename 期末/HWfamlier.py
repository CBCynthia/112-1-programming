import copy
def find(dic:dict, start='A', end='B', string='', arr=[]):
    string+=start
    if ('B' in dic[start]):
        arr.append(string+'B')
        if('AB' in arr)and(len(arr)==1):
            del dic['A']['B']
            find(dic)
        elif(len(dic['B'])>1):del dic[start]['B']
        for j in dic:
            if ('B' in dic[j])and(j in dic[string[-1]]):
                find( dic, j, end, string,arr)
        return arr
    else:
        for i in dic[start]:
            if( i in string):
                continue
            else:
                find( dic, i, end, string,arr)
    for j in dic:
        if ('B' in dic[j])and(j in dic[string[-1]]):
            del dic[j]['B']
            find(dic)
        return arr

def main():
    a=int(input())
    A={}
    b=0
    while(b!='-1'):
        b=input()
        if (b!='-1'):
            b1=b.split(' ')
            if(b1[0] not in A):
                A[b1[0]]={}
            A[b1[0]][b1[1]]=int(b1[2])
    #print('A',A)
    A1=copy.deepcopy(A)
    if (len(A)==a):
        f=find(A)
        #print('f',f)
        #print('A1',A1)
        f1=sorted(f,key=len)
        #print('f1',f1)
        print(len(f1[0])-1)
        for i1 in f1[0]:
            print(i1+' ',end='')
        print()
        arr=[]
        for i1 in range(len(f1)):
            s=0
            for i in range(1,len(f1[i1])):
                go=A1[f1[i1][i-1]][f1[i1][i]]
                past=A1[f1[i1][i]][f1[i1][i-1]]
                if(go>=past):
                    mini=past
                else:
                    mini=go
                s+=mini
            arr.append([s,f1[i1]])
        arr.sort()
        #print(arr)
        print(arr[-1][0])
        for i2 in arr[-1][1]:
            print(i2+' ',end='')
        print()
    
main()