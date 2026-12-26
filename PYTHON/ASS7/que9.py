class counter:
    def __init__(self , value):
        self.__value=0
    def incr(self):
        self.__value+=1
        print("counter incremented by 1")
    def dcr(self):
        self.__value-=1
        print("counter decremented by 1")
    def display(self):
        print(f"value = {self.__value}")
c1=counter(0)
choice=int(input("enter 0 to increment counter / 1 to decrement / 2 to display count"))
match choice:
    case 0:c1.incr()
    case 1:c1.dcr()
    case 2:c1.display()

        