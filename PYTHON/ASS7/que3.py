class rectangle:
    def __init__(self , length , breadth):
        self.__length=length
        self.__breadth=breadth
    def print_record(self):
        return self.__length * self.__breadth

r1=rectangle(21 , 22)
print(f"Area = {r1.print_record()}")
        