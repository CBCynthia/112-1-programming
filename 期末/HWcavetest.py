def find(tre:dict,road:dict,s:str,p=0,arr=[]):
    print('tre',tre)
    p+=tre[s]
    print('s',s)
    print(p)
    if(road[s]==[])or(s in arr):
        return p
    else:
        arr.append(s)
        tre[s]=0
        M=0
        c=road[s][0]
        for i in road[s]:
            if(tre[i]>=M):
                M=tre[i]
                c=i
        print('c',c)
        road[s]=[c]
        p=find(tre,road,c,p,arr)
        return p
    
    
    
t={'1': 6, '2': 5, '3': 7, '4': 4, '5': 0}
r={'1': ['2', '4'], '2': ['3', '4'], '3': ['2', '5'], '4': ['2', '3'], '5': []}
s='1'
print(find(t,r,s))