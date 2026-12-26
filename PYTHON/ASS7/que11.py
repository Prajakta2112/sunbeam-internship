class engin:
    def __init__(self , power):
        self.__power=power
    def diplay(self):
        print(f"power = {self.__power}")
class car(engin):
    def __init__(self, power):
        super().__init__(power)
c1=car(2000)
c1.diplay()

        