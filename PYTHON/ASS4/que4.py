list1=[1,2,3,5,4]
k=list1[0]
for i in range(1,5,1 ):
    if k>list1[i]:
        max=k
    else:
        k=list1[i]
print(f"max = {k}")
