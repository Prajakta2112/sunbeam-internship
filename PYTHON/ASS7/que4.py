class circle:
    def __init__(self , radius):
        self.__radius=radius
    def print_record(self):
        return 3.14*self.__radius*self.__radius

r1=circle(7)
print(f"Area = {r1.print_record()}")