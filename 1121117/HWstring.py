def main():
    a=input()
    b=input()
    x=input()
    y=input()
    c=a+' '+b
    c1=c.split(' ')
    d=''
    for i in range(len(c1)):
        if(c1[i].lower()==x.lower()):
            c1[i]=y
        if(i!=len(c1)-1):
            d+=c1[i]+' '
        else:d+=c1[i]
    print(c)
    print(d)
    print('%d %d'%(len(c)-c.count(' '),len(d)-d.count(' ')))
    d1=d.split(' ')
    e=''
    for j in range(len(c1)):
        if(d1[j].lower()==y.lower()):
            d1[j]=y[::-1]
        if(j!=len(d1)-1):
            e+=d1[j]+' '
        else:e+=d1[j]
    print(e)
    c3=''
    for k in range(0,len(c),abs(len(x)-len(y))):
        if(k!=0)and(c3[-1]==' ')and(c[k]==' '):
            continue
        else:c3+=c[k]
    print(c3)
    
main()