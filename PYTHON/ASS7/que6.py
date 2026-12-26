class claculator:
    def __init__(self , a:int , b:int):
        self.__a=a
        self.__b=b
    def add(self):
        return self.__a+self.__b
    def sub(self):
        return self.__a-self.__b
    def mul(self):
        return self.__a*self.__b
    def div(self):
        return self.__a/self.__b

c1=claculator(21,22)
print(f"addition = {c1.add()}")
print(f"subtraction = {c1.sub()}")
print(f"addition = {c1.mul()}")
print(f"addition = {c1.div()}")

        