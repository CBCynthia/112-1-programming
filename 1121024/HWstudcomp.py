def dou(po):
    q=['S','H','D','C']
    for i in range(4):
        #print("dou: %i"%po.count(q[i]))
        if po.count(q[i])>=2:
            return "error"
        else:
            return 1

def check(C,a):
    C=A
    for j in range(a):
        for jj in range(6):
            c=C[j][jj]
            for k in range(j):
                for kk in range(6):
                    if (c==C[k][kk]):
                        return '00'

def distin(card):
    ty={'S':4,'H':3,'D':2,'C':1}
    nu={'A':1,'2':2,"3":3,"4":4,"5":5,"6":6,"7":7,"8":8,"9":9,"10":10,"J":11,"Q":12,"K":13}
    score=[]
    for i in range(5):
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
    return classify(score)

def classify(card):
    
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
        return 9
    elif (4 in nu):
        return 8
    elif(3 in nu)and(2 in nu):
        return 7
    elif (5 in co):
        return 6
    elif ('11111' in carn) or (carn[0]+carn[-1]=='11111'):
        return 5
    elif (3 in nu):
        return 4
    elif (nu.count(2)==2):
        return 3
    elif (nu.count(2)==1):
        return 2
    else:
        return 1
        
def main(a):
    B=[]
    for i in range(a):
        b=input()
        c=b.split()
        A.append(c)
    for j in range(a):
        card=distin(A[j][1::])
        if (card=='00')or(card==None):
            return
        B.append([A[j][0],card])
    if(check(C,a)=='00'):
        print('Duplicate deal')
        return
    x=0
    for k in range(a):
        for kk in range(a):
            if (B[k][1]==None)or(B[kk][1]==None):
                x=1
            elif B[k][1]>B[kk][1]:
                temp=B[k]
                B[k]=B[kk]
                B[kk]=temp
    if(x==0):
        for ii in range(a):
            print('%s %d'%(B[ii][0],B[ii][1]))

a=int(input())
A=[]
C=[]
main(a)