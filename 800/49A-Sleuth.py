s=input()
l=s.strip('.,?,!,')
a=l.split()
if a[-1][-1] in 'aeiouyAEIOUY':
    print('YES')
else:
    print('NO')

    