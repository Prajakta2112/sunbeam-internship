class stu:
    def __init__(self , name:str , marks:int):
        self.__name=name
        self.__marks=marks
    def print_record(self):
        print(f"name = {self.__name}")
        print(f"age = {self.__marks}")

p1=stu('Prajakta' , 95)
p1.print_record()