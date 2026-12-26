class bankacc:
    def __init__(self , acc_no , balance):
        self.acc_no=acc_no
        self.__balance=balance
    def deposite(self):
        money=int(input("enter the amount of money you want to deposite"))
        self.__balance=self.__balance+money
        print(f" Balance = {self.__balance}")
    def withdraw(self):
        money=int(input("enter the amount of money you want to withdraw"))
        if self.__balance>money:
            self.__balance=self.__balance-money
            print(f"your current balance = {self.__balance}")
        else:
            print("you have insufficient balance!!")
b1=bankacc(21222 , 2000)
b1.deposite()
b1.withdraw()
