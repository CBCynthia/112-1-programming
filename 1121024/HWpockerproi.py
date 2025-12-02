def player(ps):
    a1=input()
    ps+=change(a1)
    return ps

def pc():
    if (psum>10.5):
        return '0'
    else:
        a2=input()
        return a2
    
def computer(cs):
    b1=input()
    cs+=change(b1)
    return cs

def cc():
    if (csum>10.5):
        return '0'
    elif ((csum<psum)or(csum<=8)):
        return 'Y'
    else:
        return 'N'
    
    
def change(c):
    point={'A':1,'2':2,"3":3,"4":4,"5":5,"6":6,"7":7,"8":8,"9":9,"10":10,"J":0.5,"Q":0.5,"K":0.5}
    p=point[c]
    return p
    
a=input()
b=input()
psum=change(a)
csum=change(b)
p1=''
c1='Y'
p1=input()
while(((p1=='Y')or(p1!='0'))and((c1=='Y')or(c1!='0'))):
    if (p1=='Y'):
        psum=player(psum)
        if(psum>10.5):
            p1='0'
            break
    if(c1=='Y'):
        c1=cc()
    if (c1=='Y'):
        csum=computer(csum)
        c1=cc()
        if (c1=='0'):
            break
    if (p1=='Y'):
        p1=pc()
    if ((psum==10.5)and(csum==10.5))or((c1=='N')and(p1=='N')):
        break
#player lose
if (p1=='0')or(((p1=='N')and(c1=='N'))and((10.5-psum)>(10.5-csum))):
    print('computer win')   
#computer lose
elif (c1=='0')or(((p1=='N')and(c1=='N'))and((10.5-csum)>(10.5-psum))):
    print('player win')
elif((c1=='0')and(p1=='0'))or(((c1=='N')and(p1=='N'))and((10.5-csum)==(10.5-psum))):
    print('it\'s a tie')