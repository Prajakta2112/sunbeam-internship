num=int(input("enter  n = "))
def no(num):
    i=0
    sum=0
    while i<=num:
        sum=sum+i
        i+=1
    print(f"sum of first {num} numbers = {sum}")
no(num)