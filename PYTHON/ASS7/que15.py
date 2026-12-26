class teacher:
    def __init__(self ,name):
        self.__name=name
    def display(self):
        print(F"name = {self.__name}")
class course(teacher):
    def __init__(self, name , couesr_name):
        super().__init__(name)
        self.__course_name=couesr_name
    def display_c(self):
        super().display()
        print(F"course name = {self.__course_name}")
ob=course("abc" , "ETC")
ob.display_c()