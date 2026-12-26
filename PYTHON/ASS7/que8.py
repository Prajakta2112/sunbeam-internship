class temp:
    def __init__(self , celc):
        self.__celc=celc
    def print_rec(self):
        far=(self.__celc * 9/5) + 32
        print(F"temp = {far}")
t1=temp(21)
t1.print_rec()