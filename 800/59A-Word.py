s=input()
uc,lc=0,0
for i in s:
    if i.isupper():
        uc+=1
    if i.islower():
        lc+=1
if uc==lc:
    s=s.lower()
elif uc>lc:
    s=s.upper()
else:
    s=s.lower()
print(s)
