class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary


class Company(Employee):
    def __init__(self, name, salary):
        super().__init__(name, salary)
        self.employees = []

    def add_employee(self, emp):
        self.employees.append(emp)

    def display(self):
        for emp in self.employees:
            print("Name:", emp.name)
            print("Salary:", emp.salary)
            print("----------------")


# Creating company
c = Company("ABC", 0)

# Adding employees
c.add_employee(Employee("Rahul", 30000))
c.add_employee(Employee("Priya", 40000))
c.add_employee(Employee("Amit", 35000))

# Display employee details
c.display()