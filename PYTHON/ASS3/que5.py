num1=int(input("enter fist no. : "))
num2=int(input("enter 2nd no. : "))
num3=int(input("enter 3rd no. : "))
def maxi(num1 , num2 , num3):
    if num1>num2:
        if num1>num3:
            return num1
        else:
             return num2
    else:
        if num2>num3:
            return num2
        else:
            return num3
res=maxi(num1 , num2 , num3)
print(f'largest number = {res}')