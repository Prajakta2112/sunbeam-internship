list1=[1,2,3,4,5 ,5 ,5]
num=int(input("enter the number"))
count=0
for i in range(0,len(list1),1):
    if num==list1[i]:
        count=count+1
    
print(f" the number occured  { count } times")