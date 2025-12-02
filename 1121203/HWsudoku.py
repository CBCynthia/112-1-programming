def block(arr):
    num=['1','2','3','4']
    for i in range(4):
        if (arr[i]!='0'):
            num.remove(arr[i])
        else:
            p=i
    return num[0],p
    
A=[]
for i in range(4):
    a=input()
    a1=a.split(' ')
    A.append(a1)
while ('0' in A[0])or('0' in A[1])or('0' in A[2])or('0' in A[3]):
    lu=[A[0][0],A[0][1],A[1][0],A[1][1]]
    ld=[A[2][0],A[2][1],A[3][0],A[3][1]]
    ru=[A[0][2],A[0][3],A[1][2],A[1][3]]
    rd=[A[2][2],A[2][3],A[3][2],A[3][3]]
    if(lu.count('0')==1):
        a0,p=block(lu)
        if(p==0):A[0][0]=a0
        elif(p==1):A[0][1]=a0
        elif(p==2):A[1][0]=a0
        else:A[1][1]=a0
    elif(ld.count('0')==1):
        a0,p=block(ld)
        if(p==0):A[2][0]=a0
        elif(p==1):A[2][1]=a0
        elif(p==2):A[3][0]=a0
        else:A[3][1]=a0
    elif(ru.count('0')==1):
        a0,p=block(ru)
        if(p==0):A[0][2]=a0
        elif(p==1):A[0][3]=a0
        elif(p==2):A[1][2]=a0
        else:A[1][3]=a0
    elif(rd.count('0')==1):
        a0,p=block(rd)
        if(p==0):A[2][2]=a0
        elif(p==1):A[2][3]=a0
        elif(p==2):A[3][2]=a0
        else:A[3][3]=a0
    for i in range(4):
        if(A[i].count('0')==1):
            a0,p=block(A[i])
            A[i][p]=a0
    for j in range(4):
        B=[A[0][j],A[1][j],A[2][j],A[3][j]]
        if(B.count('0')==1):
            a0,p=block(B)
            A[p][j]=a0
for k in range(4):
    for m in range(4):
        print('%s '%A[k][m],end='')
    print()