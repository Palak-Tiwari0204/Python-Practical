# Name     : <Your Name>
# Roll No  : <Your Roll No>
# Unit     : 3
# Question : 3.1
"""Multi-Account Banking Application."""
from datetime import datetime


class BankAccount:
    total_accounts = 0          # class variable
    interest_rate = 4.0         # class variable (percent per year)

    def __init__(self, account_number, holder, opening_balance=0.0):
        if not BankAccount.is_valid_account_number(account_number):
            raise ValueError("Account number must look like AC1001.")
        if opening_balance < 0:
            raise ValueError("Opening balance cannot be negative.")
        self._account_number = account_number     # protected
        self.holder = holder
        self.__balance = opening_balance           # private
        self.history = []
        BankAccount.total_accounts += 1
        self._log("OPEN", opening_balance)

    # ----- read-only access -----
    @property
    def account_number(self):
        return self._account_number

    @property
    def balance(self):
        return self.__balance

    def _log(self, kind, amount, note=""):
        stamp = datetime.now().strftime("%d-%b-%Y %H:%M:%S")
        self.history.append(f"{stamp} | {kind:<12} | {amount:>10.2f} | Bal: {self.__balance:>10.2f} {note}")

    # ----- operations -----
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive.")
        self.__balance += amount
        self._log("DEPOSIT", amount)

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive.")
        if amount > self.__balance:                # overdraft protection
            raise ValueError(f"Insufficient funds. Available: {self.__balance:.2f}")
        self.__balance -= amount
        self._log("WITHDRAW", amount)

    def transfer(self, other, amount):
        if other is self:
            raise ValueError("Cannot transfer to the same account.")
        self.withdraw(amount)
        other.deposit(amount)
        self._log("TRANSFER OUT", amount, f"-> {other.account_number}")
        other._log("TRANSFER IN", amount, f"<- {self.account_number}")

    def apply_interest(self):
        interest = self.__balance * BankAccount.interest_rate / 100
        self.__balance += interest
        self._log("INTEREST", interest)
        return interest

    @classmethod
    def update_interest_rate(cls, new_rate):
        if new_rate < 0:
            raise ValueError("Rate cannot be negative.")
        cls.interest_rate = new_rate

    @staticmethod
    def is_valid_account_number(number):
        return len(number) == 6 and number[:2] == "AC" and number[2:].isdigit()

    def __str__(self):
        return f"{self.account_number} | {self.holder:<12} | Balance: {self.__balance:,.2f}"


accounts = {}


def get_account(prompt):
    number = input(prompt).strip().upper()
    if number not in accounts:
        print("  Account not found.")
        return None
    return accounts[number]


def read_amount(prompt):
    try:
        return float(input(prompt))
    except ValueError:
        raise ValueError("Please enter a valid amount.")


while True:
    print("\n===== BANK MENU =====")
    print("1. Create account    2. Deposit        3. Withdraw")
    print("4. Transfer          5. Statement      6. List accounts")
    print("7. Apply interest    8. Change rate    0. Exit")
    choice = input("Choice: ").strip()
    try:
        if choice == "1":
            number = input("New account number (e.g. AC1001): ").strip().upper()
            if number in accounts:
                raise ValueError("Account already exists.")
            name = input("Holder name: ").strip()
            opening = read_amount("Opening balance: ")
            accounts[number] = BankAccount(number, name, opening)
            print("Account created.")
        elif choice == "2":
            acc = get_account("Account number: ")
            if acc:
                acc.deposit(read_amount("Amount: "))
                print("New balance:", f"{acc.balance:,.2f}")
        elif choice == "3":
            acc = get_account("Account number: ")
            if acc:
                acc.withdraw(read_amount("Amount: "))
                print("New balance:", f"{acc.balance:,.2f}")
        elif choice == "4":
            src = get_account("From account: ")
            dst = get_account("To account  : ") if src else None
            if src and dst:
                src.transfer(dst, read_amount("Amount: "))
                print("Transfer successful.")
        elif choice == "5":
            acc = get_account("Account number: ")
            if acc:
                print(f"--- Statement for {acc.account_number} ---")
                print("\n".join(acc.history))
        elif choice == "6":
            for acc in accounts.values():
                print(acc)
            print(f"Total accounts: {BankAccount.total_accounts} | Interest rate: {BankAccount.interest_rate}%")
        elif choice == "7":
            acc = get_account("Account number: ")
            if acc:
                print(f"Interest credited: {acc.apply_interest():.2f}")
        elif choice == "8":
            BankAccount.update_interest_rate(read_amount("New interest rate (%): "))
            print("Rate updated to", BankAccount.interest_rate, "%")
        elif choice == "0":
            print("Thank you for banking with us!")
            break
        else:
            print("Invalid choice.")
    except ValueError as err:
        print("Error:", err)
