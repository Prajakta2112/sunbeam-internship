list1 = [10, 20, 30, 40, 50]

flag = 1

for i in range(len(list1) - 1):
    if list1[i] > list1[i + 1]:
        flag = 0
        break

if flag == 1:
    print("List is sorted in ascending order")
else:
    print("List is not sorted in ascending order")