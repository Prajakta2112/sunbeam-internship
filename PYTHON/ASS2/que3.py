name=input("enter name")
marks=int(input("enter marks"))

def student_result(name, marks):
    if marks>40:
        print("PASS")
    else:
        print("FAIL")
student_result(name , marks)