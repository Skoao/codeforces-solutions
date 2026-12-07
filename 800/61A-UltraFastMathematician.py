s,t=input(),input()
temp=''
for i in range(len(s)):
    if s[i]==t[i]:
        temp+='0'
    else:
        temp+='1'
print(temp)