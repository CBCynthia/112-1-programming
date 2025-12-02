import copy

def main():
    a=input().split(' ')
    trea={}
    road={}
    for i in range(int(a[0])):
        b=input().split(' ')
        trea[b[0]]=int(b[1])
        road[b[0]]=[b[2],b[3]]
    for j in road:
        r=copy.copy(road[j])
        for k in road[j]:
            print(k)
            if(k=='0'):
                r.remove('0')
        road[j]=r
    print('trea',trea)
    print('road',road)

main()