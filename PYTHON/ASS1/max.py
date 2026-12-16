num1=int(input("enter fist no. : "))
num2=int(input("enter 2nd no. : "))
num3=int(input("enter 3rd no. : "))
if num1>num2:
    if num1>num3:
        print(f"{num1} is greater")
    else:
        print(f"{num2} is greater")
else:
    if num2>num3:
        print(f"{num2} is greater")
    else:
        print(f'{num3} is greater')
