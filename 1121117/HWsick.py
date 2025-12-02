import math

def main():
    n=int(input()) #總人口
    m=int(input()) #記錄幾天
    a=int(input()) #已確診人數
    b=float(input()) #一個人可傳染給多少人
    c=int(input()) #幾天後康復
    d=float(input()) #全體免疫值
    new,recover=0,0
    sick=[]
    sicked=0
    total=0
    fine=n*d
    worse=round(n*(1-d))
    for i in range(m):
        if(sicked<worse):
            if(i==0):
                new=a #新確診人數
            elif(i!=0):
                if(i>=c): #如果已經到了有人恢復的時間
                    recover=sick[i-c]
                    if(i>c):
                        fine+=sick[i-c-1]
                        d=fine/n #更新全體免疫值
                x=(b/c)*(1-d) #每日能傳染人數
                new=math.floor(total*x) #每日新增確診數
            sicked+=new
            if(sicked>worse):
                new=worse-total
                sicked=worse
            sick.append(new)
            total+=new-recover
        elif(sicked>=worse):
            if(i>=c):
                recover=sick[i-c]
            else:
                recover=0
            new=0
            sick.append(new)
            total+=new-recover
        print('%d %d %d %d'%(i+1,total,new,recover))
    print(sicked)
    
main()