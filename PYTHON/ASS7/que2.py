class person:
    def __init__(self , brand:str , model:int):
        self.__brand=brand
        self.__model__=model
    def print_record(self):
        print(f"brand = {self.__brand}")
        print(f"model = {self.__model__}")

p1=person('BMW' , 2 )
p1.print_record()