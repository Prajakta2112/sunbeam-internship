list1 = [10, 20, 30, 20, 40, 20, 50]

num = int(input("Enter element to remove: "))

list2 = []

for i in list1:
    if i != num:
        list2.append(i)

print("Updated list:", list2)