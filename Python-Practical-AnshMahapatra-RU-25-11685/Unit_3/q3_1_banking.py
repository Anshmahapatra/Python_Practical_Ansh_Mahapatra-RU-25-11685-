# Name: Ansh Mahapatra
# Roll Number: RU-25-11685
# Unit: 3
# Question Number: 3.1

# Multi-Account Banking Application


class BankAccount:
    total_accounts = 0
    interest_rate = 4.0          # percent per year

    def __init__(self, acc_no, holder, opening_balance=0.0):
        self._acc_no = acc_no             # protected
        self.holder = holder
        self.__balance = opening_balance  # private
        self.history = []
        BankAccount.total_accounts += 1
        self.history.append(f"Account opened with Rs.{opening_balance:.2f}")

    @property
    def acc_no(self):
        return self._acc_no

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit must be positive.")
            return False
        self.__balance += amount
        self.history.append(f"Deposited Rs.{amount:.2f}")
        return True

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal must be positive.")
            return False
        if amount > self.__balance:      # overdraft protection
            print("Insufficient funds! Overdraft not allowed.")
            return False
        self.__balance -= amount
        self.history.append(f"Withdrew Rs.{amount:.2f}")
        return True

    def transfer(self, other, amount):
        if self.withdraw(amount):
            other.deposit(amount)
            self.history[-1] = f"Transferred Rs.{amount:.2f} to {other.acc_no}"
            other.history[-1] = f"Received Rs.{amount:.2f} from {self.acc_no}"
            return True
        return False

    @classmethod
    def set_interest_rate(cls, rate):
        cls.interest_rate = rate

    @staticmethod
    def validate_account_number(acc_no):
        return acc_no.isdigit() and len(acc_no) == 8

    def show(self):
        print(f"\nAccount No : {self._acc_no}")
        print(f"Holder     : {self.holder}")
        print(f"Balance    : Rs.{self.__balance:.2f}")
        print("History    :")
        for h in self.history:
            print("   -", h)


accounts = {}


def read_float(p):
    while True:
        try:
            return float(input(p))
        except ValueError:
            print("Enter a valid amount.")


def find(p):
    acc = accounts.get(input(p).strip())
    if acc is None:
        print("Account not found.")
    return acc


while True:
    print("\n===== BANK MENU =====")
    print("1.Create  2.Deposit  3.Withdraw  4.Transfer  5.Show  6.Update interest rate  7.Bank info  0.Exit")
    ch = input("Choice: ").strip()
    if ch == "1":
        no = input("New 8-digit account number: ").strip()
        if not BankAccount.validate_account_number(no):
            print("Invalid account number (must be 8 digits).")
        elif no in accounts:
            print("Account already exists.")
        else:
            accounts[no] = BankAccount(no, input("Holder name: "), read_float("Opening balance: "))
            print("Account created.")
    elif ch == "2":
        a = find("Account no: ")
        if a and a.deposit(read_float("Amount: ")):
            print("Deposit successful.")
    elif ch == "3":
        a = find("Account no: ")
        if a and a.withdraw(read_float("Amount: ")):
            print("Withdrawal successful.")
    elif ch == "4":
        s = find("From account: ")
        r = find("To account: ")
        if s and r and s is not r and s.transfer(r, read_float("Amount: ")):
            print("Transfer successful.")
    elif ch == "5":
        a = find("Account no: ")
        if a:
            a.show()
    elif ch == "6":
        BankAccount.set_interest_rate(read_float("New interest rate %: "))
        print("Interest rate updated.")
    elif ch == "7":
        print("Total accounts:", BankAccount.total_accounts, "| Interest rate:", BankAccount.interest_rate, "%")
    elif ch == "0":
        print("Thank you!")
        break
    else:
        print("Invalid choice.")
