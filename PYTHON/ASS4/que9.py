list2=[1,2,3,4,5]
num=int(input("enter the number you want to search"))
flag=0
for i in range(0,5,1):
    if num==list2[i]:
        flag=1
    else:
        flag=0
if flag:
    print(f" no. fount at {list2[i] } index")
else:
    print(f" no. not found")