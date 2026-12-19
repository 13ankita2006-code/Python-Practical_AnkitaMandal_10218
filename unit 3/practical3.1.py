
# Name: Ankita Mandal
# Roll No: 10218
# Unit: 3
# Question: 3.1
# Program: Multi-Account Banking Application

class BankAccount:
    total_accounts = 0
    interest_rate = 0.04

    def __init__(self, account_number, name, balance=0):
        if not self.validate_account_number(account_number):
            raise ValueError("Invalid account number!")

        self._account_number = account_number
        self.name = name
        self.__balance = balance
        self.transaction_history = []

        BankAccount.total_accounts += 1
        self.transaction_history.append(
            f"Account created with balance: {balance}"
        )

    @staticmethod
    def validate_account_number(account_number):
        return account_number.isdigit() and len(account_number) == 10

    def deposit(self, amount):
        if amount <= 0:
            print("Amount must be positive!")
            return

        self.__balance += amount
        self.transaction_history.append(f"Deposited: {amount}")
        print("Deposit successful!")

    def withdraw(self, amount):
        if amount <= 0:
            print("Amount must be positive!")
            return

        if amount > self.__balance:
            print("Insufficient balance! Overdraft not allowed.")
            return

        self.__balance -= amount
        self.transaction_history.append(f"Withdrawn: {amount}")
        print("Withdrawal successful!")

    def transfer(self, receiver, amount):
        if amount <= 0:
            print("Amount must be positive!")
            return

        if amount > self.__balance:
            print("Insufficient balance!")
            return

        self.__balance -= amount
        receiver.__balance += amount

        self.transaction_history.append(
            f"Transferred {amount} to {receiver._account_number}"
        )

        receiver.transaction_history.append(
            f"Received {amount} from {self._account_number}"
        )

        print("Transfer successful!")

    def apply_interest(self):
        interest = self.__balance * BankAccount.interest_rate
        self.__balance += interest

        self.transaction_history.append(
            f"Interest credited: {interest:.2f}"
        )

        print(f"Interest credited: {interest:.2f}")

    def get_balance(self):
        return self.__balance

    def display_history(self):
        print("\nTransaction History:")
        for transaction in self.transaction_history:
            print(transaction)

    @classmethod
    def update_interest_rate(cls, rate):
        if rate < 0:
            print("Interest rate cannot be negative!")
            return

        cls.interest_rate = rate
        print("Interest rate updated successfully!")


# Main Program
accounts = {}

while True:
    print("\n===== BANKING APPLICATION =====")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transfer")
    print("5. Check Balance")
    print("6. View Transaction History")
    print("7. Apply Interest")
    print("8. Update Interest Rate")
    print("9. Total Accounts")
    print("10. Exit")

    try:
        choice = int(input("Enter choice: "))
    except ValueError:
        print("Invalid choice!")
        continue

    if choice == 1:
        account_number = input("Enter 10-digit account number: ")

        if not BankAccount.validate_account_number(account_number):
            print("Invalid account number!")
            continue

        if account_number in accounts:
            print("Account already exists!")
            continue

        name = input("Enter account holder name: ")

        try:
            balance = float(input("Enter opening balance: "))
            if balance < 0:
                print("Opening balance cannot be negative!")
                continue
        except ValueError:
            print("Invalid balance!")
            continue

        accounts[account_number] = BankAccount(
            account_number, name, balance
        )

        print("Account created successfully!")

    elif choice in [2, 3, 5, 6, 7]:
        account_number = input("Enter account number: ")

        if account_number not in accounts:
            print("Account not found!")
            continue

        account = accounts[account_number]

        if choice == 2:
            try:
                amount = float(input("Enter deposit amount: "))
                account.deposit(amount)
            except ValueError:
                print("Invalid amount!")

        elif choice == 3:
            try:
                amount = float(input("Enter withdrawal amount: "))
                account.withdraw(amount)
            except ValueError:
                print("Invalid amount!")

        elif choice == 5:
            print("Account Holder:", account.name)
            print("Balance:", account.get_balance())

        elif choice == 6:
            account.display_history()

        elif choice == 7:
            account.apply_interest()

    elif choice == 4:
        sender_number = input("Enter sender account number: ")
        receiver_number = input("Enter receiver account number: ")

        if sender_number not in accounts or receiver_number not in accounts:
            print("One or both accounts not found!")
            continue

        if sender_number == receiver_number:
            print("Cannot transfer to the same account!")
            continue

        try:
            amount = float(input("Enter transfer amount: "))
            accounts[sender_number].transfer(
                accounts[receiver_number], amount
            )
        except ValueError:
            print("Invalid amount!")

    elif choice == 8:
        try:
            rate = float(input("Enter new interest rate (e.g. 0.05): "))
            BankAccount.update_interest_rate(rate)
        except ValueError:
            print("Invalid rate!")

    elif choice == 9:
        print("Total Accounts Created:", BankAccount.total_accounts)
        print("Current Interest Rate:", BankAccount.interest_rate)

    elif choice == 10:
        print("Thank you for using the banking application!")
        break

    else:
        print("Invalid choice! Please try again.")
        continue
