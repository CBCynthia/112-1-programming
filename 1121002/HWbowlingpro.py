All=[]
sum=0
for i in range(10): 
    a=int(input()) #1~10場輸入
    if (a==10)and(i!=9):
        All.insert(i,[10,0])
    elif (i!=9)and(a!=10):
        b=int(input())
        All.insert(i,[a,b])
    elif (i==9)and(a==10): #第10局一次倒
        b=int(input())
        c=int(input())
        All.insert(i,[10,0,b,c])
    elif (i==9)and(a!=10):
        b=int(input())
        if (a+b==10):
            c=int(input())
            All.insert(i,[a,b,c,0])
        else:
            All.insert(i,[a,b,0,0])
    #print('-------%d-------'%(i+1))
#print(All)

for j in range(10): #1~10場結算
    if (j!=9)and(All[j][0]==10):#一球10
        if (All[j+1][0]!=10):#下一球不是10
            sum+=All[j][0]+All[j+1][0]+All[j+1][1]
        elif (All[j+1][0]==10)and(j<8):#下一球是10且在第九局之前
            sum+=All[j][0]+All[j+1][0]+All[j+2][0]
        elif (All[j+1][0]==10)and(j>=8):
            sum+=All[j][0]+All[j+1][0]+All[j+1][2]
    elif (j!=9)and(All[j][0]+All[j][1]==10):#兩球10
        sum+=All[j][0]+All[j][1]+All[j+1][0]
    elif (All[j][0]+All[j][1]!=10): #一般得分
        sum+=All[j][0]+All[j][1]
    elif (j==9)and(All[j][0]==10):#十局一10
        sum+=All[j][0]+All[j][2]+All[j][3]
    elif (j==9)and(All[j][0]+All[j][1]==10):#十局二10
        sum+=All[j][0]+All[j][1]+All[j][2]

print(sum)