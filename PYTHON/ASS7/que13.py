class address:
    def __init__(self , city , state):
        self.__city=city
        self.__state=state
    def diaplay(self):
        print(F"City = {self.__city}")
        print(F"State = {self.__state}")
class person(address):
    def __init__(self, city, state ,name):
        super().__init__(city, state)
        self.__name=name
    def display_p(self):
        super().diaplay()
        print(f"name = {self.__name}")
    
ob=person("jsp" , " maha" , "abc")
ob.display_p()
    