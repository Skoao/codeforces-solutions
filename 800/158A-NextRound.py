n,k=map(int,input().split())
count=0
a=list(map(int,input().split()))
for j in a:
    if j>=a[k-1] and j>0:
        count+=1
print(count)