num=int(input())
S=[]
E=[]
for i in range(num):
    start=int(input())
    end=int(input())
    S.append(start)
    E.append(end)
m=S[0]
for i in range(num):
	if (E[i]>=S[i+1]): 
        
    elif (E[i]<S[i+1]):
		