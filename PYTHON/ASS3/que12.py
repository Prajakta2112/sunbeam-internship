num=int(input('enter the number'))
def fact(num):
    fact=1
    i=1
    for i in range(1,num+1,1):
        fact=fact*i
    print(f"factorial={fact}")
fact(num)

