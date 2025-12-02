def find(dic:dict, start='A', end='B', string='', arr=[]):
    string+=start
    print('-----------------------')
    print('string03',string)
    print('dic04',dic)
    print('start05',start)
    print('B' in dic[start])
    if ('B' in dic[start]):
        arr.append(string+'B')
        print('arr09',arr)
        if('AB' in arr)and(len(arr)==1):
            del dic['A']['B']
            find(dic)
        elif(len(dic['B'])>1):del dic[start]['B']
        for j in dic:
            if ('B' in dic[j]):
                print('dic25',dic,'\nj25',j)
                find( dic, j, end, string,arr)
        return arr
    else:
        for i in dic[start]:
            print('dic[start]17',dic[start])
            if( i in string):
                continue
            else:
                find( dic, i, end, string,arr)
                print('arr22',arr)
    for j in dic:
        if ('B' in dic[j])and(j in dic[string[-1]]):
            print('dic25',dic,'\nj25',j)
            find( dic, j, end, string,arr)
        return arr

print(find({'C': {'A': 3, 'B': 6}, 'A': {'C': 1}, 'B': {'C': 8, 'E': 3}, 'D': {'E': 1}, 'E': {'D': 2, 'B': 1}}))