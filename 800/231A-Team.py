n=int(input())
count=0
for i in range(n):
    a,b,c=map(int,input().split())
    sum=0
    sum=a+b+c
    if sum>=2:
        count+=1
print(count)

