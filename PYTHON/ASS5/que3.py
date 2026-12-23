stu={'abc' : 90 , 'def' : 45 , 'ghi' : 56}
print(f" {stu}")
stu['pqr']=96
print(f" {stu}")
name=input("enter the name of student you want to search : ")
if name in stu:
    print(f"student found")
else:
    print("student not found")
s_name=input("enter the name of student whose marks you want to update : ")
if s_name in stu:
    m=int(input("enter marks"))
    stu[s_name]=m
    print("marks updated!!")
    print(f" {stu}")
else:
    print("there is no such student !!")
del_name=input("enter the name of student you want to delete : ")
if del_name in stu:
    del stu[del_name]
    print("name removed!!")
    print(f" {stu}")
max_value=0
for key, value in stu.items():
    if value > max_value:
        max_value = value
        max_key = key