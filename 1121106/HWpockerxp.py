def change(c):
    point={'A':1,'2':2,"3":3,"4":4,"5":5,"6":6,"7":7,"8":8,"9":9,"10":10,"J":0.5,"Q":0.5,"K":0.5}
    p=point[c]
    return p

def licen(s):
    ch='Y'
    ss=change(s)
    while(ch=='Y')and(ss<10.5):
        cc=input()
        c1=cc.split(' ')
        ch=c1[0]
        if (ch=='N'):
            return ss
        ss+=change(c1[1])
    if ss>10.5:
        return 0
    else:
        return ss
    
a=int(input())
m=input()
money=m.split(' ')
c=input()
card=c.split(' ')
score=[]
for i in range(1,a+1):
    score.insert(i,licen(card[i]))
cm=0
if (score.count(0)+score.count(10.5)==a):
    for i in range(a):
        if(score[i]==0):
            print('Player%d -%s'%(i+1,money[i]))
            cm+=int(money[i])
        elif(score[i]==10.5):
            print('Player%d +%s'%(i+1,money[i]))
            cm-=int(money[i])
    if(cm>=0):
        print('Computer +%d'%cm)
    else:
        print('Computer %d'%cm)
else:
    cs=change(card[0])
    ms=sorted(score)
    while(0 in ms):
        ms.remove(0)
    mini=ms[0]
    
    while(cs<=mini)and(cs<10.5):
        ccard=input()
        cs+=change(ccard)
    if (cs>10.5):
        cs=0
    for j in range(a):
        if(score[j]>cs)or(score[j]==10.5):
            print('Player%d +%s'%(j+1,money[j]))
            cm-=int(money[j])
        elif(score[j]<=cs):
            print('Player%d -%s'%(j+1,money[j]))
            cm+=int(money[j])
    if(cm>=0):
        print('Computer +%d'%cm)
    else:
        print('Computer %d'%cm)