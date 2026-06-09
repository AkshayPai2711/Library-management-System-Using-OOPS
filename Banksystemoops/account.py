class BankAccount:
    def __init__(self,acc_no,name,balance=0):
        self.acc_no=acc_no
        self.name=name
        self.__balance=balance

    def deposit(self,amount):
        if amount > 0:
            self.__balance +=amount
        else:
            print("Invalid Amount")

    def withdraw(self,amount):
        if self.__balance>amount:
            print("Insufficient Balance")
        elif amount<=0:
            print("Invalid Amount")
        else:
            self.__balance-=amount
            print("Withdraw Successful")

    def get_balance(self):
        return self.__balance
    
    def get_details(self):
        return f"Account No:{self.acc_no}\n,Name:{self.name}\n,Balance:{self.__balance}"
