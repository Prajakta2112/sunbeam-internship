num=int(input('enter tthe number'))
def count(num):
    rev=0
    num1=num
    while num>0:
        digit=num%10
        rev=rev*10+digit
        num//=10
    if num1==rev:
        print("number is pallendrome")
    else:
        print("number is not pallendrome")
count(num)