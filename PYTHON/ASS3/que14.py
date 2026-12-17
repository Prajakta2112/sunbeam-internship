num=int(input('enter tthe number'))
def count(num):
    rev=0
    while num>0:
        digit=num%10
        rev=rev*10+digit
        num//=10
    print(f"Reverse = {rev}")
count(num)