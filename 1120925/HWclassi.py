a=input()
a1=int(input())
A=["","",""]
for i in range(a1):
    A[i]=input()
b=input()
b1=int(input())
B=["","",""]
for j in range(b1):
    B[i]=input()
c=input()
c1=int(input())
C=["","",""]
for k in range(c1):
    C[i]=input()
x=1
day=['1','2','3','4','5']
clas=['a','b','c','1','2','3','4','5','6','7','8','9','']
aday=[q for q in A for w in day if q==w]
bday=[q for q in B for w in day if q==w]
cday=[q for q in C for w in day if q==w]
acls=[q for q in A for w in clas if q==w]
bcls=[q for q in B for w in clas if q==w]
ccls=[q for q in C for w in clas if q==w]
if ((a1>3)or(a1<1)) or ((b1>3)or(b1<1)) or ((c1>3)or(c1<1)):
    print('-1')
    x=0
elif (aday==0)or(bday==0)or(cday==0)or(acls==0)or(bcls==0)or(ccls==0):
            print('-1')
            x=0
if x==1:
    ab= [q1 for q1 in A for w1 in B if q1==w1]
    ab1=len(ab)
    if ab1!=0:
        for l in range(ab1):
            print(a,",",b,",",ab[l])
   
    bc=[q3 for q3 in B for w3 in C if q3==w3]
    bc1=len(bc)
    print(bc)
    if bc1!=0:
        for n in range(bc1):
            print(b,",",c,",",bc[n])
    
    ac= [q2 for q2 in A for w2 in C if q2==w2]
    ac1=len(ac)
    if ac1!=0:
        for m in range(ac1):
            print(a,",",c,",",ac[m])
    if (ab1==0)and(bc1==0)and(ac1==0):
        print("correct")