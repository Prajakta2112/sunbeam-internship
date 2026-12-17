def calculate_salary():
    salary=int(input("enter your sallary"))
    HRA=salary*0.2
    DA=salary*0.1
    Gross_salary=salary+HRA+DA
    if Gross_salary>50000:
        bonous=Gross_salary*0.05
    else:
        bonous=Gross_salary*0.02
    print(f"Salary = {salary} , Gross salary = {Gross_salary} , bonous= {bonous} , Total salary = {Gross_salary+bonous}")
calculate_salary()