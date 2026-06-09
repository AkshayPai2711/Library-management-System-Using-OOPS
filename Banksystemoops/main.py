from bank import Bank

bank=Bank()

while True:
    print("\n--- BANK MENU ---")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Check Balance")
    print("5. Show All Accounts")
    print("6. Exit")
    try:
        choice=input("ENTER THE CHOICE:")

        if choice=="1":
            name=str(input("Enter Your Name:"))
            balance=float(input("Enter Your Balance:"))
            bank.create_account(name, balance)
        elif choice == "2":
            acc_no = int(input("Enter account number: "))
            amount = float(input("Enter amount: "))
            bank.deposit(acc_no, amount)

        elif choice == "3":
            acc_no = int(input("Enter account number: "))
            amount = float(input("Enter amount: "))
            bank.withdraw(acc_no, amount)

        elif choice == "4":
            acc_no = int(input("Enter account number: "))
            bank.check_balance(acc_no)

        elif choice == "5":
            bank.show_all_accounts()

        elif choice == "6":
            print("Thank you!")
            break

        else:
            print("Invalid choice")
    except ValueError:
        print("Invalid Input Provided")


