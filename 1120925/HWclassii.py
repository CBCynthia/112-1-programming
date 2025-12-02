def Q(a,a1,A,b,b1,B,c,c1,C):
    day=['1','2','3','4','5']
    clas=['a','b','c','1','2','3','4','5','6','7','8','9']
    x1=[]
    #檢查課堂節數輸入是否正確
    for ai in range(a1):
        if ((A[ai][0] in day)==False):
            x='1'
            x1.append(x)
        elif ((A[ai][0] in day)==True):
            x='0'
            x1.append(x)
        if ((A[ai][1] in clas)==False):
            x='1'
            x1.append(x)
        elif ((A[ai][1] in clas)==True):
            x='0'
            x1.append(x)
    for bi in range(b1):
        if ((B[bi][0] in day)==False):
            x='1'
            x1.append(x)
        elif ((B[bi][0] in day)==True):
            x='0'
            x1.append(x)
        if ((B[bi][1] in clas)==False):
            x='1'
            x1.append(x)
        elif ((B[bi][1] in clas)==True):
            x='0'
            x1.append(x)
    for ci in range(c1):
        if ((C[ci][0] in day)==False):
            x='1'
            x1.append(x)
        elif ((C[ci][0] in day)==True):
            x='0'
            x1.append(x)
        if ((C[ci][1] in clas)==False):
            x='1'
            x1.append(x)
        elif ((C[ci][1] in clas)==True):
            x='0'
            x1.append(x)
    if ((a1>3)or(a1<1))or((b1>3)or(b1<1))or((c1>3)or(c1<1))or(('1' in x1)==True):
        print('-1')
    elif (('1' in x1)==False):
        ab= [q1 for q1 in A for w1 in B if q1==w1]
        ab1=len(ab)
        if ab1!=0:
            for l in range(ab1):
                print("%s,%s,%s"%(a,b,ab[l]))
        ac= [q2 for q2 in A for w2 in C if q2==w2]
        ac1=len(ac)
        if ac1!=0:
            for m in range(ac1):
                print("%s,%s,%s"%(a,c,ac[m]))
        bc=[q3 for q3  in B for w3 in C if q3==w3]
        bc1=len(bc)
        if bc1!=0:
            for n in range(bc1):
                print("%s,%s,%s"%(b,c,bc[n]))
        if (ab1==0)and(bc1==0)and(ac1==0):
            print("correct")
a=input()
a1=int(input())
A=[]
for ia in range(a1):
    a11=input()
    A.insert(ia,a11)
b=input()
b1=int(input())
B=[]
for ib in range(b1):
    b11=input()
    B.insert(ib,b11)
c=input()
c1=int(input())
C=[]
for ic in range(c1):
    c11=input()
    C.insert(ic,c11)
Q(a,a1,A,b,b1,B,c,c1,C)