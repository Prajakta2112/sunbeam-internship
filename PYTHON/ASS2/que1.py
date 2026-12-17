def show_details():
    name=input("enter name")
    age=int(input("enter age"))
    city=input("enter city")
    print("--------INFO--------")
    print(f"name = {name}")
    print(f"age = {age}")
    print(f"city = {city}")
    if age<18:
        print("MINOR")
    elif age>18 and age <59:
        print("ADULT")
    else:
        print("senior citizen")
show_details()