num=int(input('enter tthe number'))
def count(num):
    count=0
    num1=num
    print(f"count = {count}")
    while num>0:
        num=num//10
        count+=1
    print(f"there are {count} digits in {num1}")
count(num)