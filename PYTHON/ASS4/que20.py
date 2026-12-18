list1 = [10, 50, 30, 80, 60]

largest = list1[0]
second = None

for i in list1:
    if i > largest:
        second = largest
        largest = i
    elif i < largest:
        if second is None or i > second:
            second = i

if second is None:
    print("Second largest element does not exist")
else:
    print("Second largest element:", second)