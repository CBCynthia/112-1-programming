ppl_num = int(input())
ans = []
for i in range(ppl_num):
    x = float(input())
    ans.append(float(x))

ans2 = sorted(ans)
tmp = 0

for i in ans2:
    if tmp < ans2.count(i):
        a = i
        tmp = ans2.count(i)
print(a)