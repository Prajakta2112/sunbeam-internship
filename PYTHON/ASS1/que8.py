call=int(input('Enter the total no. of calls you made : '))
if call<=100:
    bill=200
    print(f'Your vill : {bill}')
elif call>150:
    c=call-100
    bill=(c*0.60)+200
    print(f'Your vill : {bill}')
elif call>200:
     c=call-100
     bill=(c*0.50)+200
     print(f'Your vill : {bill}')
else:
    c=call-100
    bill=(c*0.40)+200
    print(f'Your vill : {bill}')