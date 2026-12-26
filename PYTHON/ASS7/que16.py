class Student:
    def __init__(self, name):
        self.name = name


class Classroom(Student):
    def __init__(self, name):
        super().__init__(name)
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def display(self):
        for student in self.students:
            print(student.name)


# Creating classroom
c = Classroom("Class A")

# Adding students
c.add_student(Student("Rahul"))
c.add_student(Student("Priya"))
c.add_student(Student("Amit"))

# Display names
c.display()