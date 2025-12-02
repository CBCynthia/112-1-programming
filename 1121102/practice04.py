def check(arr,a):
    for i in range(a):
        #print('QQ0')
        for j in range(1,len(arr[i])):
            #print('QQ1')
            cn=arr[i][j]
            for ii in range(i+1,a):
                #print('QQ2')
                for jj in range(1,len(arr[ii])):
                    #print('QQ3')
                    #print('a=%s, b=%s'%(cn,arr[ii][jj]))
                    if(cn==arr[ii][jj]):
                        print('%s and %s conflict on %s'%(arr[i][0],arr[ii][0],cn))
                

a=int(input())
cl=[]
for i in range(a):
    c=[]
    name=input()
    c.append(name)
    b=int(input())
    for j in range(b):
        cc=input()
        c.append(cc)
    cl.append(c)
check(cl,a)