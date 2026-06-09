from account import BankAccount

class Bank:
    def __init__(self):
        self.accounts = {}
        self.next_acc_no = 1001

    def create_account(self, name, balance):
        acc = BankAccount(self.next_acc_no, name, balance)
        self.accounts[self.next_acc_no] = acc
        print(f"Account created! Your account number is {self.next_acc_no}")
        self.next_acc_no += 1

    def find_account(self, acc_no):
        return self.accounts.get(acc_no)

    def deposit(self, acc_no, amount):
        acc = self.find_account(acc_no)
        if acc:
            acc.deposit(amount)
        else:
            print("Account not found")

    def withdraw(self, acc_no, amount):
        acc = self.find_account(acc_no)
        if acc:
            acc.withdraw(amount)
        else:
            print("Account not found")

    def check_balance(self, acc_no):
        acc = self.find_account(acc_no)
        if acc:
            print("Balance:", acc.get_balance())
        else:
            print("Account not found")

    def show_all_accounts(self):
        if not self.accounts:
            print("No accounts available")
        else:
            for acc in self.accounts.values():
                print(acc.get_details())