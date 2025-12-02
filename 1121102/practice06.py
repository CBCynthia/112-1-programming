def get(s):
    face={'A':1,'2':2,'3':3,'4':4,'5':5,'6':6,'7':7,'8':8,'9':9,'10':10,'J':0.5,'Q':0.5,'K':0.5}
    cn=1
    ch='Y'
    while(ch!='N'):
        a1=input()
        a2=a1.split(' ')
        ch=a2[0]
        s+=face[a2[1]]
        cn+=1
        if (s>10.5):
            return 0
        elif (s<=10.5)and()

face={'A':1,'2':2,'3':3,'4':4,'5':5,'6':6,'7':7,'8':8,'9':9,'10':10,'J':0.5,'Q':0.5,'K':0.5}
a=int(input())
m=input()
m1=m.split(' ')
c=input()
c1=c.split(' ')
c2=[]
for i in range(a+1):
    cc=face[c1[i]]
    c2.append(cc)
for j in range(1,a+1):
    score=get(c2[i])