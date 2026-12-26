class battery:
    def __init__(self , capacity):
        self.__capacity=capacity
    def display(self):
        print(F"capacity = {self.__capacity}")
class mobile(battery):
    def __init__(self, capacity):
        super().__init__(capacity)
ob=mobile(70000)
ob.display()
    