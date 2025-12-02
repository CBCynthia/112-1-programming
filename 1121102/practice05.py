def check(arr):
    suit={'S':4,'H':3,'D':2,'C':1}
    face={'A':1,'2':2,'3':3,'4':4,'5':5,'6':6,'7':7,'8':8,'9':9,'10':10,'J':11,'Q':12,'K':13}
    for i in range(2):
        for j in range(5):
            if(len(arr[i][j])==2)and((arr[i][j][-1] not in suit)or(arr[i][j][0] not in face))or((len(arr[i][j])>2)and(arr[i][j][0:-1]!='10')):
                print('Error input')
                return
    for i1 in range(2):
        for j1 in range(5):
            c=arr[i1][j1]
            for i2 in range(i1,2):
                for j2 in range(j1+1,5):
                    if(c==arr[i2][j2]):
                        print('Duplicate deal')
                        return
    return True
def con(arr):
    suit={'S':4,'H':3,'D':2,'C':1}
    face={'A':1,'2':2,'3':3,'4':4,'5':5,'6':6,'7':7,'8':8,'9':9,'10':10,'J':11,'Q':12,'K':13}
    color=[0 for i in range(4)]
    for k in range(5):
        aa=suit[arr[k][-1]]
        color[aa-1]+=1
    num=[0 for i in range(13)]
    for k1 in range(5):
        bb=face[arr[k1][0:-1]]
        num[bb-1]+=1
    s=''
    for k2 in range(13):
        s+=str(num[k2])
    s1=s.split('0')
    #print(s1)
    if (5 in color)and(('11111' in s1)or(s1[0]+s1[-1]=='11111')):return 9
    elif (4 in num):return 8
    elif(3 in num)and(2 in num):return 7
    elif(5 in color):return 6
    elif('11111' in s1)or(s1[0]+s1[-1]=='11111'):return 5
    elif(3 in num):return 4
    elif(num.count(2)==2):return 3
    elif(num.count(2)==1):return 2
    else:return 1

card=[]
for i in range(2):
    a=input()
    a1=a.split(' ')
    card.append(a1)
if (check(card)):
    ans=[]
    for j in range(2):
        a2=con(card[j])
        ans.append(a2)
    if ans[0]>ans[1]:
        print(ans[0])
    else:
        print(ans[1])