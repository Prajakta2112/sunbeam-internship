a=int(input("enter length of side 1"))
b=int(input("enter length of side 2"))
c=int(input("enter length of side 3"))
def valid(a,b,c):
    if a+b>c and b+c>a and c+a>b:
        print("triangle is valid")
    else:
        print("triangle is invalid")
valid(a,b,c)