class person:
    def __init__(self , name:str , age:int):
        self.__name=name
        self.__age=age
    def print_record(self):
        print(f"name = {self.__name}")
        print(f"age = {self.__age}")

p1=person('Prajakta' , 21)
p1.print_record()