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

b=['3','5','7','8']
di={'1': {'2'}, '2': {'3', '1'}, '3': {'9', '4', '2'}, '4': {'5', '3'}, '5': {'6', '4'}, '6': {'5', '7'}, '7': {'6', '8'}, '8': {'7', '9'}, '9': {'10', '8', '3'}, '10': {'9'}}

'''b=['2','4']
di={'2': {'1', '4'}, '1': {'4', '2'}, '4': {'5', '3', '1', '2'}, '5': {'4'}, '3': {'4'}}
'''
'''di={'1': {'5', '4'}, '4': {'3', '1'}, '3': {'2', '4'}, '5': {'1', '2'}, '2': {'5', '3'}, '6': {'9', '8'}, '9': {'6'}, '8': {'7', '6'}, '7': {'8'}}
b=['4','6','8']'''
a=[]
for i in b:
    print('b',i)
    a1=find(di,i,'10',[],[])
    print('-------------------------------------------')
    if(a1==None)or(a1==[]):continue
    else:a.append(a1)
print(a)
'''a1=find(di,'3','10')
print(a1)'''

