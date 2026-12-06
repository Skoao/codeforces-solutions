n=int(input())
for i in range(n):
    w=input('')
    if len(w)>10:
        s=w[0]+str(len(w)-2)+w[len(w)-1]
        
        print(s)
    else:
        print(w)
        

         