sub1=int(input('enter marks : '))
sub2=int(input('enter marks : '))
sub3=int(input('enter marks : '))

avg=(sub1+sub2+sub3)/3

if avg>=90:
    print('A grade')
elif avg>80 and avg<89:
    print('B grade')
elif avg>70 and avg<79:
    print('C grade')
elif avg>60 and avg<69:
    print('D grade')
else:
    print('F grade')