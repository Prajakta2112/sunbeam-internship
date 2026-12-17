num=int(input('enter no. : '))
def no(num):
    if num>0:
        return 'positive'
    elif num<0:
        return 'negative'
    else:
        return 'zero'

res=no(num)
print(f"number is {res}")