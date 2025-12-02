def dou(po):
    q=['S','H','D','C']
    for i in range(4):
        #print("dou: %i"%po.count(q[i]))
        if po.count(q[i])>=2:
            return "error"
        else:
            return 1
        
def distin(card):
    ty={'S':4,'H':3,'D':2,'C':1}
    nu={'A':1,'2':2,"3":3,"4":4,"5":5,"6":6,"7":7,"8":8,"9":9,"10":10,"J":11,"Q":12,"K":13}
    score=[]
    for i in range(5):
        #print('---%d---'%i)
        if (len(card[i])>2)and('10' not in card[i])or(dou(card[i])=='error')or(card[i][-1] not in ty)or((len(card[i])==2)and((card[i][0] not in nu)or(card[i][1] not in ty))):
            print('Error input')
            return
        elif(len(card[i])==3)and('10' in card[i]):
            a=10
            b=ty[card[i][-1]]
            score.insert(i,[b,a])
        elif(card[i][0] in nu)and(card[i][-1] in ty):
            a=nu[card[i][0]]
            b=ty[card[i][-1]]
            score.insert(i,[b,a])
    score.sort()
    #print(score)
    return classify(score)

def classify(card):
    for i in range(1,len(card)):
        if card[i-1]==card[i]:
            print('Duplicate deal')
            return
    color=[0 for i in range(4)]
    num=[0 for j in range(13)]
    for j in range(5):
        color[card[j][0]-1]+=1
        num[card[j][1]-1]+=1
    return pick(color,num)
    
def pick(co,nu):
    #順子
    #print(co)
    #print(nu)
    b=''
    for i in range(13):
        b+=str(nu[i])
    carn=b.split('0')
    #print(carn)
    if (('11111' in carn) or (carn[0]+carn[-1]=='11111'))and(5 in co):
        print('9')
    elif (4 in nu):
        print('8')
    elif(3 in nu)and(2 in nu):
        print('7')
    elif (5 in co):
        print('6')
    elif ('11111' in carn) or (carn[0]+carn[-1]=='11111'):
        print('5')
    elif (3 in nu):
        print('4')
    elif (nu.count(2)==2):
        print('3')
    elif (nu.count(2)==1):
        print('2')
    else:
        print('1')
        
a=input()
#a='7S 7H 7D 6C 6S'
b=a.split()
distin(b)