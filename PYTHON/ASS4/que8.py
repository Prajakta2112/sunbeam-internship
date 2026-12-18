list1=[1,2,3,4,5]
count=0
c=0
for i in range(0,5,1):
    if list1[i]>0:
        count=count+1
    elif list1<0:
        c=c+1
    else:
        n=None
print(f" positive no = { count } ")
print(f" negative no = { c } ")